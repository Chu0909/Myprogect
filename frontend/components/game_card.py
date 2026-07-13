import requests
import streamlit as st

from api.client import (
    add_favorite,
    delete_game,
    get_error_message,
    remove_favorite,
)
from auth.state import is_admin, is_authenticated


def render_favorite_button(game: dict, key_prefix: str) -> None:
    if not is_authenticated():
        st.caption("Войдите, чтобы добавить запись в избранное.")
        return

    game_id = game["id"]
    is_favorite = game.get("is_favorite", False)
    button_text = "Убрать из избранного" if is_favorite else "В избранное"

    if st.button(button_text, key=f"{key_prefix}_favorite_{game_id}"):
        try:
            if is_favorite:
                response = remove_favorite(game_id)
            else:
                response = add_favorite(game_id)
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

        st.subheader(game["title"])
        st.write(game.get("short_description", ""))

        render_favorite_button(game, key_prefix="card")

        if st.button("Подробнее", key=f"card_details_{game_id}"):
            st.session_state["selected_game_id"] = game_id
            st.switch_page("pages/details.py")

        render_admin_actions(game_id, key_prefix="card")