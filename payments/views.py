import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.conf import settings

from .utils import generate_timestamp, generate_password
from .auth import get_access_token

@api_view(["POST"])
def stk_push(request):
    phone = request.data.get("phone")
    amount = request.data.get("amount")

    # Validate input
    if not phone or not amount:
        return Response({"error": "Phone and amount are required"}, status=400)
    try:
        amount = int(amount)
    except ValueError:
        return Response({"error": "Amount must be a number"}, status=400)

    # Normalize phone number to 254 format
    if phone.startswith("0"):
        phone = "254" + phone[1:]

    access_token = get_access_token()
    timestamp = generate_timestamp()
    password = generate_password(timestamp)

    payload = {
        "BusinessShortCode": settings.BUSINESS_SHORTCODE,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": settings.BUSINESS_SHORTCODE,
        "PhoneNumber": phone,
        "CallBackURL": settings.MPESA_CALLBACK_URL,
        "AccountReference": "ShopX",
        "TransactionDesc": "ShopX Payment"
    }

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(
            "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest",
            json=payload,
            headers=headers,
            timeout=30
        )
        return Response(response.json())
    except requests.RequestException as e:
        return Response({"error": str(e)}, status=500)


@api_view(["POST"])
def mpesa_callback(request):
    print("MPESA CALLBACK DATA:", request.data)
    return Response({"ResultCode": 0, "ResultDesc": "Accepted"})
