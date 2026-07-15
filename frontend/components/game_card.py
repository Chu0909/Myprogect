import requests
import streamlit as st

# ИСПРАВЛЕННЫЙ БЛОК ИМПОРТА:
from api.client import (
    add_favourite,       # Исправлено имя (было add_favourite)
    remove_favourite,    # Исправлено имя (было remove_favourite)
    delete_game,
    get_error_message,

)
from auth.state import is_admin, is_authenticated

def render_favourite_button(games: dict, key_prefix: str) -> None:
    if not is_authenticated():
        st.caption("Войдите, чтобы добавить запись в избранное.")
        return

    game_id = games["id"]
    is_favourite = games.get("is_favorite", False)
    button_text = "Убрать из избранного" if is_favourite else "В избранное"

    if st.button(button_text, key=f"{key_prefix}_favorite_{game_id}"):
        try:
            if is_favourite:
                response = remove_favourite(game_id)
            else:
                user_id = st.session_state["profile"]["id"]
                response = add_favourite(game_id, user_id)
        except requests.RequestException:
            st.error("Не удалось выполнить запрос к backend.")
            return

        if response.ok:
            st.rerun()
        else:
            st.error(get_error_message(response))


def render_admin_actions(game_id: int, key_prefix: str) -> None:
    if not is_admin():
        return

    edit_column, delete_column = st.columns(2)

    if edit_column.button(
        "Редактировать",
        key=f"{key_prefix}_edit_{game_id}",
    ):
        st.session_state["edit_game_id"] = game_id
        st.switch_page("pages/edit_game.py")

    if delete_column.button(
        "Удалить",
        key=f"{key_prefix}_delete_{game_id}",
        type="primary",
    ):
        try:
            response = delete_game(game_id)
        except requests.RequestException:
            st.error("Не удалось выполнить запрос к backend.")
            return

        if response.ok:
            st.success("Запись удалена.")
            st.switch_page("pages/catalog.py")
        else:
            st.error(get_error_message(response))


def render_game_card(game: dict) -> None:
    game_id = game["id"]

    with st.container(border=True):
        if game.get("image_url"):
            st.image(game["image_url"], use_container_width=True)
        else:
            st.info("Изображение не добавлено")

        st.subheader(game["Name"])
        st.write(game.get("short_description", ""))

        render_favourite_button(game, key_prefix="card")

        if st.button("Подробнее", key=f"card_details_{game_id}"):
            st.session_state["selected_game_id"] = game_id
            st.switch_page("pages/details.py")

        render_admin_actions(game_id, key_prefix="card")


