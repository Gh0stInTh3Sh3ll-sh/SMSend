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

#Parser
parser = argparse.ArgumentParser(
                    prog='SendSMS',
                    description='This program can send one SMS per day completly free',
                    epilog='Author @Gh0stInTh3Sh3ll-sh')

parser.add_argument('-n', '--number', help="Example: --number +11111111111")

args = parser.parse_args()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://textbelt.com/purchase/?generateKey=1", wait_until="networkidle")
    #waiting for JS complete the input where are the API_KEY

    api_key = page.locator("#api-key").input_value().strip()
    browser.close()

args.number = args.number.strip().replace("+",'')

print(args.number)


