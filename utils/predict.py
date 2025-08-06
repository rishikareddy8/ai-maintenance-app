import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load model once
model = load_model("model/issue_classifier.h5")

# Define class labels
labels = ["civil", "electrical", "plumbing"]

def predict_issue(img_file):
    
    img = image.load_img(img_file, target_size=(224, 224))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)
    predicted_class = labels[np.argmax(prediction)]
    confidence = float(np.max(prediction))

    return predicted_class, confidence