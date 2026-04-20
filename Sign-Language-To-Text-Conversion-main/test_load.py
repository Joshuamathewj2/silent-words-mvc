
import keras
print(f"Keras version: {keras.__version__}")
from keras.models import model_from_json

try:
    from keras.models import Sequential
    from keras.layers import Dense, Dropout, Flatten, Conv2D, MaxPooling2D, InputLayer
    custom_objects = {
        'Sequential': Sequential,
        'Dense': Dense,
        'Dropout': Dropout,
        'Flatten': Flatten,
        'Conv2D': Conv2D,
        'MaxPooling2D': MaxPooling2D,
        'InputLayer': InputLayer
    }
    with open(r"Models\model_new.json", "r") as f:
        model_json = f.read()
    model = model_from_json(model_json, custom_objects=custom_objects)
    print("Model loaded, now calling summary...")
    model.summary()
    print("Success summary")
except Exception as e:
    import traceback
    traceback.print_exc()
    print(f"Failed: {e}")
