SendSMS

Project that allows sending text messages through the Textbelt API.

It allows sending only 1 message per day, and the Textbelt API itself has restrictions depending on the phone number's country.

Installation

pip install -r requirements.txt
playwright install chromium

Usage

Send by typing the message in the console:

python3 SMSender.py -n +11111111111

Send using a text file:

python3 SMSender.py -n +11111111111 -f message.txt
