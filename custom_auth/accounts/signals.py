


from django.dispatch import receiver
from django.db.models.signals import post_save

from django.contrib.auth.models import User
from django.core.mail import send_mail



@receiver(post_save,sender=User)
def send_notification(sender,instance,created,**kwargs):
    if created:
        print("hello")
        send_mail("User Registration Confirmation",
                  "Thank you for registering new user account",
                  "itsbhavyark@gmail.com",
                  [instance.email,],
                  fail_silently=True)

        # Download the helper library from https://www.twilio.com/docs/python/install
        import os
        from twilio.rest import Client

        from dotenv import load_dotenv
        load_dotenv()
        import os
        account_sid=os.getenv('account_sid')
        auth_token=os.getenv('auth_token')

        client = Client(account_sid, auth_token)

        message = client.messages.create(
            to="+917893441060",
            from_="+17372212163",
            body="sms_appointment_reminders",
        )

        print(message.sid)