import requests
from streamlit import session_state, secrets
from typing import Any

import requests

BACKEND_URL = secrets.BACKEND_URL

LOGIN_ENDPOINT = f"{BACKEND_URL}/auth/login/"
REGISTER_ENDPOINT = f"{BACKEND_URL}/auth/register/"
PROFILE_ENDPOINT = f"{BACKEND_URL}/users/me/"
GAME_ENDPOINT = f"{BACKEND_URL}/game/"
FAVOURITES_ENDPOINT = f"{BACKEND_URL}/favourites"


def register(email: str, password: str, full_name: str) -> requests.Response:
    data = {
        "email": email,
        "password": password,
        "full_name": full_name,
    }
    return requests.post(REGISTER_ENDPOINT, json=data)


def login(email: str, password: str) -> requests.Response:
    data = {
        "email": email,
        "password": password,
    }
    response = requests.post(LOGIN_ENDPOINT, json=data)

    # Автоматически сохраняем токен в сессию при успешном входе
    if response.ok:
        token = response.json().get("access_token")
        if token:
            session_state["access_token"] = token

    return response


def request_with_authorization_header(
        request_type: str,
        endpoint: str,
        params: dict | None = None,
        payload: dict | None = None,
) -> requests.Response:
    # Использование .get() предотвращает KeyError, если токена нет
    token = session_state.get("access_token", "")
    headers = {
        "Authorization": f"Bearer {token}"
    }

    if request_type == "GET":
        response = requests.get(endpoint, headers=headers, params=params)
    elif request_type == "POST":
        response = requests.post(endpoint, headers=headers, params=params, json=payload)
    elif request_type == "PATCH":
        response = requests.patch(endpoint, headers=headers, params=params, json=payload)
    elif request_type == "DELETE":
        response = requests.delete(endpoint, headers=headers, params=params)
    else:
        raise ValueError("Неизвестный тип запроса")

    # Если JWT больше не действителен, очищаем сессию
    if response.status_code == 401:
        session_state.pop("access_token", None)
        session_state.pop("profile", None)

    return response


def get_error_message(response: requests.Response) -> str:
    try:
        detail = response.json().get("detail")
        # Если бэкенд вернул сложный объект ошибок (валидация Pydantic)
        if isinstance(detail, list):
            return ", ".join([f"{err.get('loc')}: {err.get('msg')}" for err in detail])
        return str(detail or f"Ошибка backend: HTTP {response.status_code}")
    except ValueError:
        return f"Ошибка backend: HTTP {response.status_code}"


def get_profile() -> requests.Response:
    return request_with_authorization_header("GET", PROFILE_ENDPOINT)


def get_games() -> requests.Response:
    if session_state.get("access_token"):
        return request_with_authorization_header("GET", GAME_ENDPOINT)
    return requests.get(GAME_ENDPOINT)


def get_game(game_id: int) -> requests.Response:
    # Защита от двойного слэша перед ID
    endpoint = f"{GAME_ENDPOINT.rstrip('/')}/{game_id}/"

    if session_state.get("access_token"):
        return request_with_authorization_header("GET", endpoint)
    return requests.get(endpoint)


def get_favourites(user_id) -> requests.Response:
    print(f"{FAVOURITES_ENDPOINT}/{user_id}")
    return request_with_authorization_header("GET", f"{FAVOURITES_ENDPOINT}/{user_id}")


def add_favourite(game_id, user_id: int) -> requests.Response:
    if not session_state.get("access_token"):
        st.error("Пожалуйста, войдите в систему.")
        st.stop()

    profile = session_state.get("profile")
    if not profile:
        profile_response = get_profile()
        if profile_response.ok:
            profile = profile_response.json()
            session_state["profile"] = profile
        else:
            st.error("Не удалось получить профиль.")
            st.stop()

    user_id = profile.get("id") or profile.get("user_id") or profile.get("id_user")

    # Формируем payload с правильным ключом game_id
    payload = {
        "game_id": int(game_id),  # БЕЗ буквы 's' на конце!
        "user_id": int(user_id)
    }

    return request_with_authorization_header(
        "POST",
        FAVOURITES_ENDPOINT,
        payload=payload
    )


def remove_favourite(game_id: int) -> requests.Response:
    endpoint = f"{FAVOURITES_ENDPOINT.rstrip('/')}/{game_id}/"
    return request_with_authorization_header("DELETE", endpoint)


def create_game(payload: dict) -> requests.Response:
    return request_with_authorization_header(
        "POST",
        GAME_ENDPOINT,
        payload=payload,
    )


def update_game(game_id: int, payload: dict) -> requests.Response:
    endpoint = f"{GAME_ENDPOINT.rstrip('/')}/{game_id}/"
    return request_with_authorization_header(
        "PATCH",
        endpoint,
        payload=payload,
    )


def delete_game(game_id: int) -> requests.Response:
    endpoint = f"{GAME_ENDPOINT.rstrip('/')}/{game_id}/"
    return request_with_authorization_header("DELETE", endpoint)

BACKEND_URL = "http://127.0.0.1:8000"


def upload_image(uploaded_file: Any) -> dict:
    files = {
        "file": (
            uploaded_file.name,
            uploaded_file.getvalue(),
            uploaded_file.type,
        )
    }

    response = requests.post(
        f"{BACKEND_URL}/images/upload",
        files=files,
    )

    return response.json()
