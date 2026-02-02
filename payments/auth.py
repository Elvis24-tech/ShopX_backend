import requests
from requests.auth import HTTPBasicAuth
from django.conf import settings

def get_access_token():
    url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    response = requests.get(
        url,
        auth=HTTPBasicAuth(
            settings.CONSUMER_KEY,
            settings.CONSUMER_SECRET
        )
    )
    return response.json().get("access_token")
