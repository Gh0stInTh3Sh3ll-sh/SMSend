#Utilizaaremos el endpoint de textbelt

#Librerias
import requests, argparse
from playwright.sync_api import sync_playwright



#Banner
print(
"""
         .e$$$$e.
       e$$$$$$$$$$e
      $$$$$$$$$$$$$$
     d$$$$$$$$$$$$$$b
     $$$$$$$$$$$$$$$$
    4$$$$$$$$$$$$$$$$F
    4$$$$$$$$$$$$$$$$F
     $$$" "$$$$" "$$$
     $$F   4$$F   4$$
     '$F   4$$F   4$"
      $$   $$$$   $P
      4$$$$$"^$$$$$%
       $$$$F  4$$$$
        "$$$ee$$$"
        . *$$$$F4
         $     .$
         "$$$$$$"
          ^$$$$
            ""   
""")

#Functions
def sendSMS(num, message, api):
  resp = requests.post('https://textbelt.com/text', {
    'phone': num,
    'message': message,
    'key': api,
  })
  data = resp.json()
  
  if data.get("success") == True:
    print("[+] Message sent successfully!!")
  else:
    print("[-] Error:" + data.get("error"))

  print(resp.json())


def verification(num,mess, api):
  print(f"*******************************\nNumber: {num}\nMessage: {mess}\n*******************************\n")
  option = input("¿Continue? (Y/N): ").lower()
  if option == "y":
    sendSMS(num,mess,api)
  else:
    print("No message was sent")




#Parser
parser = argparse.ArgumentParser(
                    prog='SMSend',
                    description='This program can send one SMS per day completly free',
                    epilog='Author @Gh0stInTh3Sh3ll-sh')

parser.add_argument('-n', '--number', help="Number of the objective\nExample: --number +11111111111")
parser.add_argument('-f', '--file', help="Text file with the message\n Example: --file archive.txt")
args = parser.parse_args()



#This is for get the API
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://textbelt.com/purchase/?generateKey=1", wait_until="networkidle")
    #waiting for JS complete the input where are the API_KEY

    api_key = page.locator("#api-key").input_value().strip()
    browser.close()

args.number = args.number.strip().replace("+",'')

print(args.number)

if args.file == None and args.number != None:
  message = input("Enter the message: \n")
  verification(args.number,message,api_key)

elif args.file != None and args.number != None:
  with open(args.file,"r",encoding="utf-8") as file:
    message = file.read()
    verification(args.number,message,api_key)

else:
  print("Error: Something was wrongs, check parameters")

