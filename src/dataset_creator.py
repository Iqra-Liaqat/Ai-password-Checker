import random
import string
import pandas as pd

def generate_password(length):
    characters = string.ascii_letters + string.digits + "!@#$%^&*()"
    return ''.join(random.choice(characters) for _ in range(length))

def extract_features(password):
    return {
        "length": len(password),
        "digits": sum(c.isdigit() for c in password),
        "uppercase": sum(c.isupper() for c in password),
        "lowercase": sum(c.islower() for c in password),
        "symbols": sum(c in "!@#$%^&*()" for c in password),
        "unique_chars": len(set(password))
    }

def label_strength(features):
    if features["length"] < 6 or features["symbols"] == 0:
        return "Weak"
    elif features["length"] < 10:
        return "Medium"
    else:
        return "Strong"

data = []

for _ in range(1000):
    pwd = generate_password(random.randint(4, 16))
    features = extract_features(pwd)
    features["strength"] = label_strength(features)
    data.append(features)

df = pd.DataFrame(data)
df.to_csv("data/generated_passwords.csv", index=False)

print("Dataset created successfully!")
