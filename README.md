# House Price Prediction System

This project is a full-stack machine learning application that predicts house prices based on user-provided features such as location, number of bedrooms, bathrooms, and area. The system evaluates multiple regression models and exposes predictions through a REST API built with Flask, with a frontend implemented in Vue.js.

---

## Overview

The application processes housing data, trains multiple regression models, compares their performance using the R² metric, and returns predictions from each model. The best-performing model is identified automatically based on evaluation results.

---

## Features

- Data preprocessing and cleaning using Pandas
- Encoding of categorical variables for model compatibility
- Training and evaluation of multiple regression models:
  - Linear Regression
  - Decision Tree Regressor
  - Random Forest Regressor
  - XGBoost Regressor
- Model comparison using R² score
- REST API for real-time predictions
- Frontend interface built with Vue.js for user interaction

---

## Tech Stack

**Backend:**
- Python
- Flask
- Flask-CORS

**Machine Learning:**
- scikit-learn
- XGBoost
- Pandas

**Frontend:**
- Vue.js

---

## Project Structure
