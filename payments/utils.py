import base64
from datetime import datetime
from django.conf import settings


def generate_timestamp():
    return datetime.now().strftime("%Y%m%d%H%M%S")


def generate_password(timestamp):
    data = f"{settings.BUSINESS_SHORTCODE}{settings.PASSKEY}{timestamp}"
    encoded = base64.b64encode(data.encode())
    return encoded.decode("utf-8")
