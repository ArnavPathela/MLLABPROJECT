# House Price Prediction System

This project is a full-stack machine learning application that predicts house prices based on user inputs such as location, number of bedrooms, bathrooms, and area. The system evaluates multiple regression models and exposes predictions through a Flask-based REST API, with a Vue.js frontend for interaction.

## Overview

The application processes housing data, trains multiple regression models, compares their performance using the R² metric, and returns predictions from each model. The best-performing model is identified automatically.

## Features

- Data preprocessing and cleaning using Pandas
- Encoding of categorical variables
- Training and evaluation of multiple models:
  - Linear Regression
  - Decision Tree Regressor
  - Random Forest Regressor
  - XGBoost Regressor
- Model comparison using R² score
- REST API for predictions
- Vue.js frontend for user interaction

## Tech Stack

**Backend**
- Python
- Flask
- Flask-CORS

**Machine Learning**
- scikit-learn
- XGBoost
- Pandas

**Frontend**
- Vue.js

## Project Structure

- MLLABPROJECT/
  - backend/
    - app.py
  - ui/
  - mel.csv

## Dataset

The dataset contains housing data with the following features:
- Suburb (location)
- Bedrooms
- Bathrooms
- Building area
- Price

Missing values are removed, and relevant columns are selected and renamed.

## Model Workflow

1. Load and preprocess dataset
2. Encode categorical variables
3. Split data into training and testing sets
4. Train multiple regression models
5. Evaluate models using R² score
6. Select the best-performing model

## API

**Endpoint**  
POST /predict

**Request Body**
```json
{
  "location": "Suburb_Name",
  "bedrooms": 3,
  "bathrooms": 2,
  "area": 150
}
```

**Response**
```json
{
  "Linear Regression": {
    "price": 123456.78,
    "confidence": 85.23,
    "is_best": false
  },
  "Random Forest": {
    "price": 130000.50,
    "confidence": 91.10,
    "is_best": true
  }
}
```

## Running the Project

**Backend**
- Install dependencies: `pip install -r requirements.txt`
- Run server: `python app.py`

**Frontend**
- `cd ui`
- `npm install`
- `npm run serve`

## Learning Outcomes

- End-to-end ML pipeline development
- Model comparison and evaluation
- Building REST APIs for ML models
- Integrating backend with frontend

## Author

Arnav Pathela  
B.Tech Computer Science Engineering, Manipal University Jaipur  
B.S Data Science and Applications, IIT Madras
