# 🛠️ AI Maintenance Issue Classifier

An AI-powered web application that helps communities quickly identify and categorize maintenance issues. This app uses MobileNetV2 with transfer learning to classify uploaded images into Civil, Plumbing, or Electrical categories. Built with Streamlit for a clean and interactive user experience.

## ✨ Features

- Upload an image of a maintenance issue
- Automatic classification: Civil, Plumbing, or Electrical
- Powered by MobileNetV2 Transfer Learning
- Simple and responsive Streamlit frontend
- Includes pre-trained model (issue_classifier.h5) and sample test images

## 📂 Project Structure

AI_MAINTENANCE_APP/
├── app/
│ └── app.py # Streamlit app
├── dataset/ # Sample dataset (civil, electrical, plumbing)
├── model/
│ └── issue_classifier.h5 # Pre-trained model
├── test_images/ # Example test images
├── utils/
│ └── predict.py # Prediction helper functions

## 🚀 How to Run Locally

```bash
git clone https://github.com/rishikareddy8/ai-maintenance-app.git
cd ai-maintenance-app
pip install -r requirements.txt
streamlit run app/app.py
```
