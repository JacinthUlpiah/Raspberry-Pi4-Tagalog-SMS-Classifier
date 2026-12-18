import re

def clean_sms(text):
    """Clean an SMS message while preserving its original meaning."""
    text = str(text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()
