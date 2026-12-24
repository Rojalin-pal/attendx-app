import base64
from pathlib import Path
import streamlit as st


_LOGO_PATH = Path(__file__).resolve().parents[2] / "assets" / "logo.jpg"


@st.cache_data
def _get_logo_data_uri() -> str:
    if not _LOGO_PATH.exists():
        return ""
    encoded = base64.b64encode(_LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def header_home():
    logo_uri = _get_logo_data_uri()
    logo_img = (
        f"<img src='{logo_uri}' alt='AttendX logo' "
        f"style='width:84px; height:84px; border-radius:20px; object-fit:cover; "
        f"border:1px solid rgba(31,26,23,0.1); box-shadow:0 12px 28px rgba(31,26,23,0.1);' />"
        if logo_uri
        else ""
    )

    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; width:100%; margin:0.5rem 0 2.25rem; text-align:center;">
            {logo_img}
            <div style="margin:0.85rem 0 0.35rem; font-family:'Sniglet', system-ui, sans-serif; font-weight:800; font-size:3.25rem; line-height:1.05; color:#1F1A17; letter-spacing:0.01em; text-align:center;">
                AttendX
            </div>
            <p style="margin:0; font-family:'Plus Jakarta Sans', sans-serif; font-size:0.95rem; font-weight:500; color:#6B5F55; letter-spacing:0.02em; text-align:center;">
                AI-Powered Classroom Attendance System
            </p>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    logo_uri = _get_logo_data_uri()
    logo_img = (
        f"<img src='{logo_uri}' alt='AttendX logo' "
        f"style='width:54px; height:54px; border-radius:14px; object-fit:cover; "
        f"border:1px solid rgba(31,26,23,0.1); box-shadow:0 6px 16px rgba(31,26,23,0.08);' />"
        if logo_uri
        else ""
    )

    st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:flex-start; gap:14px; white-space:nowrap;">
            {logo_img}
            <div>
                <div style="margin:0; font-family:'Sniglet', system-ui, sans-serif; font-weight:800; font-size:1.95rem; line-height:1.05; color:#1F1A17; white-space:nowrap;">
                    AttendX
                </div>
                <p style="margin:2px 0 0; font-family:'Plus Jakarta Sans', sans-serif; font-size:0.78rem; font-weight:500; color:#6B5F55; white-space:nowrap;">
                    Smart Attendance Portal
                </p>
            </div>
        </div>
    """, unsafe_allow_html=True)
