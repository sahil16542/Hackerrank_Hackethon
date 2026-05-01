# agent/safety.py

def detect_risk(text):
    risk_keywords = [
        "fraud", "unauthorized", "hacked",
        "stolen", "legal", "chargeback"
    ]
    
    return any(word in text.lower() for word in risk_keywords)