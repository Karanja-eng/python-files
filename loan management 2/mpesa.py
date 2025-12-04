import requests
import base64
import json
from datetime import datetime
import os

class MpesaGateway:
    def __init__(self):
        #sandbox credentials to replace with my own credentials
        self.consumer_key = os.getenv('MPESA_CONSUMER_KEY')
        self.consumer_secret = os.getenv('MPESA_CONSUMER_SECRET')
        self.base_url = 'https://sandbox.safaricom.co.ke' #sandbox url
        self.passkey = os.getenv('MPESA_PASSKEY')
        self.business_shortcode = os.getenv('MPESA_BUSINESS_SHORTCODE')
    def get_access_token(self):
        """Generate Mpesa Acces Token"""

        auth = base64.b64encode(f"{self.consumer_key}:{self.consumer_secret}".encode()).decode()
        headers = {
            'Authorization': f'Basic {auth}'
        }
        response = requests.get(
            f'{self.base_url}/oauth/v1/generate?grant_type = client_credentials',
            headers = headers
        )
        return response.json().get('access_token')
    def generate_password(self):
        """Generate Mpesa Api password"""
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        password_string = f"{self.business_shortcode}{self.passkey}{timestamp}"
        return base64.b64encode(password_string.encode()).decode()
    
    def initiate_stk_push(self, phone_number, amount, account_reference):
        
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        password = self.generate_password()

        access_token = self.get_access_token()
        payload = {
            "businessShortCode":self.business_shortcode,
            "Password":password,
            "Timestamp": timestamp,
            "TranscactionType": "CustomerPayBillOnline",
            "Amount":amount,
            "PartyA": phone_number,
            "PartyB": self.business_shortcode,
            "PhoneNumber": phone_number,
            "CallBackURL": "https://your-callback-url.com/mpesa_callback",
            "AccountReference": account_reference,
            "TransactionDesc": "Loan Reayment"
        }
        headers = {
            'Authorization': f'Bearer { access_token}',
            'Content-Type': 'application/json'
        }
        response = requests.post(
            f'{self.base_url}/mpesa/stkpush/v1/processrequest',json = payload,headers = headers
        )
        return response.json()