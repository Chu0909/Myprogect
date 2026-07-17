import requests
import streamlit as st

from api.client import get_error_message, get_favourites
from auth.state import require_login
from components.game_card import render_game_card

# 1. Проверяем авторизацию пользователя
require_login()
st.header("Избранное")

# 2. Достаем профиль из сессии Streamlit
profile = st.session_state.get("profile")

if not profile:
    st.error("Данные профиля не найдены в сессии. Попробуйте перезайти.")
    st.stop()

# 3. Извлекаем user_id из словаря профиля (проверьте точное имя ключа в вашем бэкенде)
user_id = profile.get("id") or profile.get("user_id") or profile.get("id_user")

if not user_id:
    st.error("В данных вашего профиля отсутствует ID пользователя.")
    st.stop()

# 4. Теперь безопасно передаем определенную переменную в функцию
try:
    response = get_favourites(user_id)  # Аргумент теперь точно существует!
except requests.RequestException:
    st.error("Не удалось выполнить запрос к backend.")
    st.stop()

if not response.ok:
    st.error(get_error_message(response))
    st.stop()

games = response.json()

if not games:
    st.info("В избранном пока ничего нет.")
    st.stop()

# Отрисовываем карточки игр
for game in games:
    render_game_card(game)
