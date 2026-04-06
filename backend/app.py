from flask import Flask, request, jsonify
from flask_cors import CORS

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

app = Flask(__name__)
CORS(app)



df = pd.read_csv("mel.csv") # load dataset 

df = df[['Suburb', 'Bedroom2', 'Bathroom', 'BuildingArea', 'Price']]   #renaming
df.columns = ['Location', 'Bedrooms', 'Bathrooms', 'Area', 'Price']
df.dropna(inplace=True) #removing rows with missing values


le = LabelEncoder()
df['Location'] = le.fit_transform(df['Location'])  #Converting categorical location into numerical values

X = df[['Location', 'Bedrooms', 'Bathrooms', 'Area']]   # X independent variables used for prediction
y = df['Price']  # y  dependent variable

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42      # Splitting dataset into training and testing sets
)



models = {     
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(),     # Initializing different regression models
    "Random Forest": RandomForestRegressor(n_estimators=100),      
    "XGBoost": XGBRegressor(n_estimators=100, verbosity=0)
}

results = {}
trained_models = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    r2 = r2_score(y_test, y_pred)
                                          #Training each model, making predictions, and evaluating performance using R² score
                                           #Storing both trained models and their scores for comparison
    results[name] = {"R2": r2}
    trained_models[name] = model

best_model_name = max(results, key=lambda x: results[x]["R2"])    # Selecting the model with highest R² score as the best model



@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    suburb = data.get("location")
    bedrooms = data.get("bedrooms")
    bathrooms = data.get("bathrooms")
    area = data.get("area")

    if suburb in le.classes_:
        location = le.transform([suburb])[0]    # Encoding suburb into numerical value using LabelEncoder
    else:
        location = 0

    user_df = pd.DataFrame([{    # Creating a DataFrame with user input to match model input format
        "Location": location,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Area": area
    }])

    response = {}

    for name, model in trained_models.items():
        pred = model.predict(user_df)[0]
        confidence = float(results[name]["R2"] * 100)

        response[name] = {
            "price": round(float(pred), 2),    # predicted house price
            "confidence": round(confidence, 2),  # model performance (R²)

            "is_best": name == best_model_name    # flag for best model
        }

    return jsonify(response)



if __name__ == "__main__":
    app.run(debug=True)