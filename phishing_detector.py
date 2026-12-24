
import re
import joblib
import pandas as pd

# Load trained machine learning model
model = joblib.load("model/phishing_model.pkl")

# Suspicious keywords
suspicious_keywords = [
    "urgent", "password", "verify", "account",
    "prize", "claim", "blocked", "suspended",
    "click", "bank", "winner", "refund",
    "payment", "login", "immediately"
]

# Extract email features
def extract_features(email):
    email = str(email)

    urls = re.findall(
        r'https?://\S+|www\.\S+',
        email.lower()
    )

    keyword_count = sum(
        email.lower().count(word)
        for word in suspicious_keywords
    )

    exclamation_count = email.count("!")

    uppercase_count = sum(
        char.isupper() for char in email
    )

    uppercase_ratio = (
        uppercase_count / len(email)
        if len(email) > 0 else 0
    )

    return {
        "email_text": email,
        "url_count": len(urls),
        "keyword_count": keyword_count,
        "exclamation_count": exclamation_count,
        "uppercase_ratio": uppercase_ratio
    }


# Predict email category
def predict_email(email):
    features = extract_features(email)

    input_data = pd.DataFrame([features])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        print("\nResult: PHISHING EMAIL")
        print("Warning: This email may be suspicious.")
    else:
        print("\nResult: SAFE EMAIL")
        print("No phishing indicators detected by the model.")

    probability = model.predict_proba(input_data)[0]

    print(
        "Phishing model score:",
        round(probability[1] * 100, 2), "%"
    )


# Main program
if __name__ == "__main__":
    print("PHISHING EMAIL DETECTION SYSTEM")
    print("--------------------------------")

    email = input("Enter email content: ")

    predict_email(email)
