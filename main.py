import streamlit as st
from PIL import Image
from io import BytesIO
import random

APP_TITLE = "リプバナくじ Web版"

IMAGE_TYPES = ["png", "jpg", "jpeg", "webp"]


st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🎲",
    layout="centered"
)

st.title("🎲 リプバナくじ Web版")

st.write(
    "保存済みのリプバナ画像をアップロードすると、"
    "ランダムで1枚表示します。"
)

uploaded_files = st.file_uploader(
    "リプバナ画像をアップロードしてください",
    type=IMAGE_TYPES,
    accept_multiple_files=True
)

if "selected_file_name" not in st.session_state:
    st.session_state.selected_file_name = None

if "selected_file_bytes" not in st.session_state:
    st.session_state.selected_file_bytes = None

if "selected_mime" not in st.session_state:
    st.session_state.selected_mime = "image/png"


if uploaded_files:
    st.success(f"{len(uploaded_files)}枚の画像を読み込みました。")

    if st.button("1枚引く"):
        selected_file = random.choice(uploaded_files)

        st.session_state.selected_file_name = selected_file.name
        st.session_state.selected_file_bytes = selected_file.getvalue()
        st.session_state.selected_mime = selected_file.type

    if st.session_state.selected_file_bytes:
        image = Image.open(BytesIO(st.session_state.selected_file_bytes))

        st.image(
            image,
            caption=f"ファイル名：{st.session_state.selected_file_name}",
            use_container_width=True
        )

        st.download_button(
            label="この画像をダウンロード",
            data=st.session_state.selected_file_bytes,
            file_name=st.session_state.selected_file_name,
            mime=st.session_state.selected_mime
        )

else:
    st.info("PNG / JPG / JPEG / WEBP に対応しています。")