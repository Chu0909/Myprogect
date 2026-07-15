import requests
import streamlit as st

from api.client import get_error_message, get_game
from components.game_card import render_admin_actions, render_favourite_button


game_id = st.session_state.get("selected_game_id")

if game_id is None:
    st.info("Сначала выберите запись в каталоге.")
    st.page_link("pages/catalog.py", label="Перейти в каталог")
    st.stop()

try:
    response = get_game(game_id)
except requests.RequestException:
    st.error("Не удалось выполнить запрос к backend.")
    st.stop()

if not response.ok:
    st.error(get_error_message(response))
    st.stop()

game = response.json()

st.header(game["Name"])

# Добавьте вывод лайков под описанием
st.write(game.get("Description", ""))
st.metric(label="👍 Количество лайков", value=game.get("Count_likes", 0))
st.metric("Место в мировом рейтинге","")
render_favourite_button(game, key_prefix="details")
render_admin_actions(game["id"], key_prefix="details")
