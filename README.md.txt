# 🌱 Plant Disease Prediction Using Machine Learning

## Project Overview
This project predicts whether a plant is healthy or diseased using Machine Learning.

## Objective
To build a binary classification model that classifies plants into:
- 0 : Healthy Plant
- 1 : Diseased Plant

## Dataset
Dataset Name: Plant Disease Prediction Dataset

Source: Kaggle

Features:
- Temperature
- Humidity
- Rainfall
- Soil pH

Target Variable:
- disease_present

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit

## Machine Learning Steps
1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Selection
5. Data Preprocessing
6. Model Training
7. Model Evaluation
8. Deployment using Streamlit

## ML Algorithm Used
- Logistic Regression

## Model Evaluation
Evaluation Metrics:
- Accuracy Score
- Classification Report
- Confusion Matrix

## Project Files
- app.py : Streamlit Frontend
- plant_model.pkl : Trained ML Model
- scaler.pkl : Data Scaling File
- requirements.txt : Required Libraries

## How to Run Project

Install required libraries:

pip install -r requirements.txt


Run Streamlit app:


python -m streamlit run app.py


## Output
The application predicts whether the plant is healthy or diseased based on user input.

## Author
Pranjal Bhagat