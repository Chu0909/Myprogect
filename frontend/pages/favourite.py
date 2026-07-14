import requests
import streamlit as st

from api.client import get_error_message, get_favourites
from auth.state import require_login
from components.game_card import render_game_card


require_login()
st.header("Избранное")

try:
    response = get_favourites()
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

for game in games:
    render_game_card(games)