import base64
from pathlib import Path
import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home

_ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"


@st.cache_data
def _img_data_uri(filename: str) -> str:
    path = _ASSETS_DIR / filename
    if not path.exists():
        return ""
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def _render_card_illustration(filename: str, alt: str) -> None:
    uri = _img_data_uri(filename)
    if not uri:
        return
    st.markdown(
        f"""
        <div style="display:flex; justify-content:center; align-items:center; width:100%; margin:0.85rem 0 1.25rem;">
            <img src="{uri}" alt="{alt}"
                 style="width:220px; max-width:100%; height:auto; border-radius:16px; border:1px solid rgba(31,26,23,0.08); display:block;" />
        </div>
        """,
        unsafe_allow_html=True,
    )


def home_screen():
    style_background_home()
    style_base_layout()
    header_home()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.header("Student Portal")
        _render_card_illustration("student_icon.jpg", "Student Portal")
        st.markdown(
            "<p style='color:#6B5F55; font-size:0.92rem; margin:0 0 1.25rem; text-align:center;'>"
            "Enroll with a class QR code and track your attendance in real time."
            "</p>",
            unsafe_allow_html=True,
        )
        if st.button("Enter Student Portal", type="primary", icon=":material/arrow_outward:", icon_position="right"):
            st.session_state["login_type"] = "student"
            st.rerun()

    with col2:
        st.header("Teacher Portal")
        _render_card_illustration("teacher_icon.jpg", "Teacher Portal")
        st.markdown(
            "<p style='color:#6B5F55; font-size:0.92rem; margin:0 0 1.25rem; text-align:center;'>"
            "Take instant AI face &amp; voice attendance and manage class records."
            "</p>",
            unsafe_allow_html=True,
        )
        if st.button("Enter Teacher Portal", type="primary", icon=":material/arrow_outward:", icon_position="right"):
            st.session_state["login_type"] = "teacher"
            st.rerun()

    footer_home()
