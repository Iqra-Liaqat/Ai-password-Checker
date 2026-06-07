import joblib

# Load trained model and scaler
model = joblib.load("models/password_strength_model.pkl")
scaler = joblib.load("models/scaler.pkl")

def extract_features(password):
    return [
        len(password),
        sum(c.isdigit() for c in password),
        sum(c.isupper() for c in password),
        sum(c.islower() for c in password),
        sum(c in "!@#$%^&*()" for c in password),
        len(set(password))
    ]

def check_password_strength(password):
    features = extract_features(password)
    scaled_features = scaler.transform([features])
    prediction = model.predict(scaled_features)
    return prediction[0]
