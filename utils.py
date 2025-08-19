import random
import string
from datetime import datetime, timedelta

# In-memory storage (dict)
url_db = {}

def generate_shortcode(length=6):
    """Generate random shortcode"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def save_url(long_url, validity, custom_code=None):
    """Save long URL with expiry and return shortcode"""
    shortcode = custom_code or generate_shortcode()
    
    # Ensure uniqueness
    while shortcode in url_db:
        shortcode = generate_shortcode()

    expiry_time = datetime.utcnow() + timedelta(minutes=validity)
    url_db[shortcode] = {"long_url": long_url, "expiry": expiry_time}

    return shortcode, expiry_time

def get_url(shortcode):
    """Retrieve long URL if exists and not expired"""
    data = url_db.get(shortcode)
    if not data:
        return None, "Shortcode not found"

    if datetime.utcnow() > data["expiry"]:
        return None, "Link expired"

    return data["long_url"], None
