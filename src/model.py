import pandas as pd
from sklearn.ensemble import RandomForestRegressor

FEATURES = ["month", "promotion", "price", "temperature", "holiday"]

def train_model(data_path, model_path):
    df = pd.read_csv(data_path)
    model = RandomForestRegressor(n_estimators=180, random_state=42, min_samples_leaf=2)
    model.fit(df[FEATURES], df["units_sold"])
    import joblib
    joblib.dump(model, model_path)
    return model

def forecast(model, month, promotion, price, temperature, holiday):
    row = pd.DataFrame([{
        "month": month, "promotion": promotion, "price": price,
        "temperature": temperature, "holiday": holiday
    }])
    return max(0.0, float(model.predict(row)[0]))
