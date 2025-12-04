import africastalking

class SMSService:
    def __init__(self):
        #Configure AfricasTalking with Safaricom
        username ='your_username'  #Replace with my africastalking username
        api_key = "your_api_key"   #Replace with my Africas Talking API key
f\'ef'
        africastalking.initialize(username, api_key)
        self.sms = africastalking.SMS
    
    def send_payment_confirmation(self, phone_number, loan_details):
        """Send sma confirmation after successfull payment"""

        message = f"""Payment Received!
        Loan: {loan_details['id']}
Amount Paid: KES {loan_details['amount']}
remaining Balance: KES {loan_details['remaining_balance']}
Thank you for your timely payment!"""
        try:
            response = self.sms.send(message, [phone_number])
            return response
        except Exception as e:
            print(f"SMS sending failed: {e}")
            return None
    def send_loan_disbursment_alert(self, phone_number, loan_details):
        """Send SMS alert after loan disbursment"""
        message = f"""Loan Disbursed!
        Amount: KES {loan_details['principal']}
Interset rate: {loan_details['interset_rate']}%
First Payment Due: {loan_details['first_payment_date']}"""
        try:
            response = self.sms.send(message, [phone_number])
            return response
        except Exception as e:
            print('SMS sending failed: {e}')
            return None