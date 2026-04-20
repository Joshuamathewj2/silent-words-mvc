
import os
import json
import numpy as np
import cv2
import operator
from string import ascii_uppercase
from keras.models import model_from_json
from keras.models import Sequential
from keras.layers import Dense, Dropout, Flatten, Conv2D, MaxPooling2D, InputLayer

# Keras 3 compatibility mapping for core layers
_CUSTOM_OBJECTS = {
    'Sequential': Sequential,
    'Dense': Dense,
    'Dropout': Dropout,
    'Flatten': Flatten,
    'Conv2D': Conv2D,
    'MaxPooling2D': MaxPooling2D,
    'InputLayer': InputLayer
}

def load_and_fix_json_model(json_path):
    with open(json_path, "r") as f:
        config = json.load(f)
    if "config" in config and "layers" in config["config"]:
        layers = config["config"]["layers"]
        fixed_layers = []
        has_input_layer = False
        for layer in layers:
            if layer["class_name"] == "InputLayer":
                has_input_layer = True
                fixed_layers.append(layer)
            elif layer["class_name"] == "Conv2D":
                if "batch_input_shape" in layer["config"]:
                    if not has_input_layer:
                        input_layer = {
                            "class_name": "InputLayer",
                            "config": {
                                "batch_input_shape": layer["config"]["batch_input_shape"],
                                "dtype": layer["config"].get("dtype", "float32"),
                                "name": layer["config"]["name"] + "_input"
                            }
                        }
                        fixed_layers.append(input_layer)
                        has_input_layer = True
                    del layer["config"]["batch_input_shape"]
                fixed_layers.append(layer)
            else:
                fixed_layers.append(layer)
        config["config"]["layers"] = fixed_layers
    return model_from_json(json.dumps(config), custom_objects=_CUSTOM_OBJECTS)

class SignRecognitionInference:
    def __init__(self, models_dir):
        self.models_dir = models_dir
        
        # Load Main Model
        self.main_model = load_and_fix_json_model(os.path.join(models_dir, "model_new.json"))
        self.main_model.load_weights(os.path.join(models_dir, "model_new.h5"))
        
        # Load Sub Models
        self.model_dru = load_and_fix_json_model(os.path.join(models_dir, "model-bw_dru.json"))
        self.model_dru.load_weights(os.path.join(models_dir, "model-bw_dru.h5"))
        
        self.model_tkdi = load_and_fix_json_model(os.path.join(models_dir, "model-bw_tkdi.json"))
        self.model_tkdi.load_weights(os.path.join(models_dir, "model-bw_tkdi.h5"))
        
        self.model_smn = load_and_fix_json_model(os.path.join(models_dir, "model-bw_smn.json"))
        self.model_smn.load_weights(os.path.join(models_dir, "model-bw_smn.h5"))
        
        self.history = []
        print("[Inference] All models loaded successfully.")

    def preprocess_image(self, bgr_image):
        # The frontend sends a crop of the hand area, or the full image.
        # Original app logic:
        # 1. Flip (frontend logic handles this display-wise, we just process)
        # 2. Crop to ROI
        # 3. Grayscale -> Blur -> Adaptive Threshold -> Resize 128x128
        
        gray = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 2)
        th3 = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)
        ret, processed = cv2.threshold(th3, 70, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        
        # Final resize to model input
        final_img = cv2.resize(processed, (128, 128))
        return final_img.reshape(1, 128, 128, 1)

    def predict(self, frame):
        input_data = self.preprocess_image(frame)
        
        # Layer 1 Prediction
        res_main = self.main_model.predict(input_data)[0]
        
        prediction = {'blank': res_main[0]}
        for i, char in enumerate(ascii_uppercase):
            prediction[char] = res_main[i+1]
        
        sorted_pred = sorted(prediction.items(), key=operator.itemgetter(1), reverse=True)
        current_symbol = sorted_pred[0][0]
        
        # Layer 2 refinement
        if current_symbol in ['D', 'R', 'U']:
            res_dru = self.model_dru.predict(input_data)[0]
            sub_pred = {'D': res_dru[0], 'R': res_dru[1], 'U': res_dru[2]}
            current_symbol = sorted(sub_pred.items(), key=operator.itemgetter(1), reverse=True)[0][0]
            
        elif current_symbol in ['D', 'I', 'K', 'T']:
            res_tkdi = self.model_tkdi.predict(input_data)[0]
            sub_pred = {'D': res_tkdi[0], 'I': res_tkdi[1], 'K': res_tkdi[2], 'T': res_tkdi[3]}
            current_symbol = sorted(sub_pred.items(), key=operator.itemgetter(1), reverse=True)[0][0]
            
        elif current_symbol in ['M', 'N', 'S']:
            res_smn = self.model_smn.predict(input_data)[0]
            sub_pred = {'M': res_smn[0], 'N': res_smn[1], 'S': res_smn[2]}
            sorted_smn = sorted(sub_pred.items(), key=operator.itemgetter(1), reverse=True)
            if sorted_smn[0][0] == 'S':
                current_symbol = 'S'
            # else keep Layer 1 result (matching original logic)
            
        return current_symbol
