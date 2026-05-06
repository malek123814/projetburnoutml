import joblib
import pandas as pd

model = joblib.load("../model/best_model.pkl")
label_encoders = joblib.load("../model/label_encoders.pkl")
feature_columns = joblib.load("../model/feature_columns.pkl")


def predict_burnout(data):
    df = pd.DataFrame([data])

    for col in df.columns:
        if col in label_encoders:
            le = label_encoders[col]
            df[col] = le.transform(df[col])

    df = df[feature_columns]

    prediction = model.predict(df)[0]

    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(df)[0][1]
        percentage = round(probability * 100, 2)
    else:
        percentage = 100 if prediction == 1 else 0

    if prediction == 1:
        result = "Risque élevé de burnout"
        message = "Une attention particulière est recommandée. Ce résultat peut indiquer un niveau de stress psychologique important."
    else:
        result = "Risque faible de burnout"
        message = "Le profil analysé ne présente pas un niveau élevé de risque selon le modèle."

    return result, percentage, message