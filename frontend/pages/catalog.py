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

# ИСПРАВЛЕНО: Называем переменную во множественном числе (games), так как это список
games_list = response.json()

if not games_list:
    st.info("В каталоге пока нет записей.")
    st.stop()

columns = st.columns(3)

# ИСПРАВЛЕНО: Перебираем games_list, а каждую отдельную игру называем single_game
for index, single_game in enumerate(games_list):
    with columns[index % 3]:
        render_game_card(single_game)
