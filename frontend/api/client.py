import requests

BACKEND_URL = "http://127.0.0.1:8000"

LOGIN_ENDPOINT= f"{BACKEND_URL}/auth/login"
REGISTER_ENDPOINT= f"{BACKEND_URL}/auth/register"

def register():
    data = {
      "email": "chu09ivan@mail.ru",
      "password": "Chu09ivan@mail.ru"
    }
    with requests.Session() as s:
        response = s.post(REGISTER_ENDPOINT, json=data) # , headers={"Authorization": f"Bearer {token}"}

    return response.json()



if __name__ == "__main__":
    print(register())
