import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="
            background: #FFFDF9;
            border: 1px solid rgba(31, 26, 23, 0.12);
            border-left: 5px solid #B85D3B;
            padding: 22px 24px;
            border-radius: 16px;
            margin-bottom: 14px;
            box-shadow: 0 10px 26px rgba(31, 26, 23, 0.05);
        ">
            <h3 style="margin:0; color:#1F1A17; font-size:1.3rem; font-weight:700; font-family:'Plus Jakarta Sans', sans-serif; letter-spacing:-0.015em;">
                {name}
            </h3>
            <p style="color:#6B5F55; margin:10px 0 14px; font-size:0.88rem;">
                Code:
                <span style="background:rgba(184, 93, 59, 0.12); color:#98482B; font-weight:600; padding:3px 9px; border-radius:6px; font-size:0.82rem;">
                    {code}
                </span>
                &nbsp;&middot;&nbsp; Section: <strong style="color:#1F1A17;">{section}</strong>
            </p>
    """

    if stats:
        html += '<div style="display:flex; gap:8px; flex-wrap:wrap;">'
        for icon, label, value in stats:
            html += (
                f'<div style="background:#EFE8DC; color:#1F1A17; padding:5px 12px; '
                f'border-radius:999px; font-size:0.82rem; border:1px solid rgba(31, 26, 23, 0.08);">'
                f'{icon} <b>{value}</b> {label}</div>'
            )
        html += '</div>'

    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
