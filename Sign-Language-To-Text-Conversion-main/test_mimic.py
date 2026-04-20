
import os
os.environ["THEANO_FLAGS"] = "device=cuda, assert_no_cpu_op=True"

# EXACTLY as in Application.py
try:
    from emotion_model import detect_emotion as _detect_emotion
    print("Imported emotion_model")
except Exception as e:
    print(f"Failed to import emotion_model: {e}")

import keras
from keras.models import model_from_json
from keras.models import Sequential
from keras.layers import Dense, Dropout, Flatten, Conv2D, MaxPooling2D, InputLayer

_CUSTOM_OBJECTS = {
    'Sequential': Sequential,
    'Dense': Dense,
    'Dropout': Dropout,
    'Flatten': Flatten,
    'Conv2D': Conv2D,
    'MaxPooling2D': MaxPooling2D,
    'InputLayer': InputLayer
}

print(f"Keras version: {keras.__version__}")

try:
    with open(r"Models\model_new.json", "r") as f:
        model_json = f.read()
    print("Attempting model_from_json...")
    model = model_from_json(model_json, custom_objects=_CUSTOM_OBJECTS)
    print("Model loaded")
    model.summary()
    print("Success")
except Exception as e:
    import traceback
    traceback.print_exc()
