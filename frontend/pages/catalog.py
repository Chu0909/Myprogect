import requests
import streamlit as st

from api.client import get_error_message, get_games, get_game
from auth.state import is_admin
from components.game_card import render_game_card

st.header("Каталог")

if is_admin():
    if st.button("Создать запись"):
        st.switch_page("pages/create_game.py")

try:
    response = get_games()
except requests.RequestException:
    st.error("Backend недоступен. Проверьте запуск FastAPI.")
    st.stop()

if not response.ok:
    st.error(get_error_message(response))
    st.stop()

game = response.json()

if not game:
    st.info("В каталоге пока нет записей.")
    st.stop()

columns = st.columns(3)

for index, game in enumerate(game):
    with columns[index % 3]:
        render_game_card(game)