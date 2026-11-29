from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.datasets import fetch_california_housing
import pandas as pd
import joblib
data = fetch_california_housing()
X = pd.DataFrame(data.data, columns=data.feature_names)
Y = data.target
# Split the dataset into training and testing sets
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)   
model = RandomForestRegressor(n_estimators=300, random_state=42)
predictor = model.fit(X_train, Y_train)
Y_pred = predictor.predict(X_test)
print("Mean Squared Error:", mean_squared_error(Y_test, Y_pred))
print("R^2 Score:", r2_score(Y_test, Y_pred))
joblib.dump(predictor, 'house_price_predictor.joblib') 
joblib.dump(X.columns, 'feature_columns.joblib')