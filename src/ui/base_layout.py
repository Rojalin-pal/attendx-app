import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background-color: #F7F3EC !important;
                color: #1F1A17 !important;
            }

            .block-container {
                max-width: 980px !important;
                padding-top: 2rem !important;
                padding-bottom: 2.5rem !important;
            }

            .stApp div[data-testid="stColumn"] {
                background-color: #FFFDF9 !important;
                padding: 2.5rem 2.25rem !important;
                border-radius: 20px !important;
                border: 1px solid rgba(31, 26, 23, 0.12) !important;
                box-shadow: 0 18px 40px rgba(31, 26, 23, 0.06) !important;
                transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease !important;
                text-align: center !important;
            }

            .stApp div[data-testid="stColumn"]:hover {
                transform: translateY(-4px);
                border-color: rgba(184, 93, 59, 0.42) !important;
                box-shadow: 0 24px 52px rgba(31, 26, 23, 0.09) !important;
            }

            .stApp div[data-testid="stColumn"] [data-testid="stVerticalBlock"] {
                align-items: center !important;
            }

            .stApp div[data-testid="stColumn"] [data-testid="stImage"] {
                display: flex !important;
                justify-content: center !important;
                align-items: center !important;
                width: 100% !important;
                margin: 0.75rem auto 1rem !important;
            }

            .stApp div[data-testid="stColumn"] [data-testid="stImage"] > div {
                display: flex !important;
                justify-content: center !important;
                margin: 0 auto !important;
            }

            .stApp div[data-testid="stColumn"] [data-testid="stImage"] img {
                border-radius: 16px !important;
                border: 1px solid rgba(31, 26, 23, 0.08) !important;
                margin: 0 auto !important;
            }

            .stApp div[data-testid="stColumn"] .stButton {
                display: flex !important;
                justify-content: center !important;
                width: 100% !important;
            }

            .stApp div[data-testid="stColumn"] [data-testid="stElementContainer"] {
                width: 100% !important;
                display: flex !important;
                justify-content: center !important;
            }

            .stApp div[data-testid="stColumn"] h2,
            .stApp div[data-testid="stColumn"] [data-testid="stHeadingWithActionElements"] {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-weight: 700 !important;
                font-size: 1.45rem !important;
                letter-spacing: -0.02em !important;
                color: #1F1A17 !important;
                text-align: center !important;
                justify-content: center !important;
                margin-bottom: 0.25rem !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background-color: #F7F3EC !important;
                color: #1F1A17 !important;
            }

            .block-container {
                max-width: 1120px !important;
                padding-top: 1.75rem !important;
                padding-bottom: 3rem !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Sniglet:wght@400;800&display=swap" rel="stylesheet">
        <style>

            :root {
                --cream: #F7F3EC;
                --sand: #EFE8DC;
                --paper: #FFFDF9;
                --ink: #1F1A17;
                --ink-soft: #3A322C;
                --muted: #6B5F55;
                --line: rgba(31, 26, 23, 0.12);
                --accent: #B85D3B;
                --accent-dark: #98482B;
                --sage: #4F6D5A;
            }

            /* Hide default Streamlit chrome */
            #MainMenu, footer, header {
                visibility: hidden;
            }

            html, body {
                font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
                color: var(--ink) !important;
            }

            /* Brand title keeps Sniglet as requested */
            h1 {
                font-family: 'Sniglet', system-ui, sans-serif !important;
                font-weight: 800 !important;
                font-size: 3.4rem !important;
                line-height: 1.05 !important;
                letter-spacing: 0.01em !important;
                color: var(--ink) !important;
                margin-bottom: 0rem !important;
            }

            /* Clean professional UI headings */
            h2 {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-weight: 700 !important;
                font-size: 1.75rem !important;
                line-height: 1.2 !important;
                letter-spacing: -0.025em !important;
                color: var(--ink) !important;
                margin-bottom: 0.35rem !important;
            }

            h3, h4 {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-weight: 600 !important;
                letter-spacing: -0.015em !important;
                color: var(--ink) !important;
            }

            p, label, li, div[data-testid="stMarkdownContainer"] {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
            }

            /* Preserve Streamlit Material icon font everywhere */
            [data-testid="stIconMaterial"] {
                font-family: 'Material Symbols Rounded' !important;
                font-feature-settings: 'liga' 1 !important;
                -webkit-font-feature-settings: 'liga' 1 !important;
            }

            hr {
                border-color: var(--line) !important;
                margin: 1.5rem 0 !important;
            }

            /* Primary CTA buttons — scoped to Streamlit action buttons so widget icons stay unclipped */
            div[data-testid="stButton"] > button,
            div[data-testid="stButton"] > button[kind="primary"],
            div[data-testid="stFormSubmitButton"] > button,
            div[data-testid="stDownloadButton"] > button {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-weight: 600 !important;
                font-size: 0.94rem !important;
                border-radius: 12px !important;
                background-color: var(--accent) !important;
                color: var(--paper) !important;
                padding: 0.62rem 1.35rem !important;
                border: 1px solid var(--accent) !important;
                box-shadow: 0 6px 18px rgba(184, 93, 59, 0.2) !important;
                transition: transform 0.18s ease, background-color 0.18s ease, box-shadow 0.18s ease !important;
            }

            div[data-testid="stButton"] > button:hover,
            div[data-testid="stButton"] > button[kind="primary"]:hover,
            div[data-testid="stFormSubmitButton"] > button:hover,
            div[data-testid="stDownloadButton"] > button:hover {
                background-color: var(--accent-dark) !important;
                border-color: var(--accent-dark) !important;
                transform: translateY(-1px) !important;
                box-shadow: 0 10px 22px rgba(152, 72, 43, 0.24) !important;
            }

            div[data-testid="stButton"] > button *,
            div[data-testid="stButton"] > button[kind="primary"] *,
            div[data-testid="stFormSubmitButton"] > button *,
            div[data-testid="stDownloadButton"] > button * {
                color: var(--paper) !important;
            }

            /* Secondary button — Crisp Paper Outline */
            div[data-testid="stButton"] > button[kind="secondary"] {
                border-radius: 12px !important;
                background-color: var(--paper) !important;
                color: var(--ink) !important;
                padding: 0.6rem 1.25rem !important;
                border: 1px solid rgba(31, 26, 23, 0.18) !important;
                box-shadow: 0 2px 6px rgba(31, 26, 23, 0.04) !important;
            }

            div[data-testid="stButton"] > button[kind="secondary"]:hover {
                background-color: var(--sand) !important;
                border-color: rgba(31, 26, 23, 0.3) !important;
                box-shadow: 0 4px 10px rgba(31, 26, 23, 0.07) !important;
            }

            div[data-testid="stButton"] > button[kind="secondary"] * {
                color: var(--ink) !important;
            }

            /* Tertiary button — Soft Sand (inactive tabs / subtle actions) */
            div[data-testid="stButton"] > button[kind="tertiary"] {
                border-radius: 12px !important;
                background-color: var(--sand) !important;
                color: var(--ink-soft) !important;
                padding: 0.6rem 1.2rem !important;
                border: 1px solid var(--line) !important;
                box-shadow: none !important;
            }

            div[data-testid="stButton"] > button[kind="tertiary"]:hover {
                background-color: #E6DDD0 !important;
                border-color: rgba(31, 26, 23, 0.22) !important;
            }

            div[data-testid="stButton"] > button[kind="tertiary"] * {
                color: var(--ink) !important;
            }

            /* Clean styling for audio recorder controls (prevent clipping of Download / Clear buttons) */
            div[data-testid="stAudioInput"] {
                overflow: visible !important;
            }

            div[data-testid="stAudioInput"] button {
                padding: 0.35rem !important;
                border-radius: 8px !important;
                box-shadow: none !important;
                transform: none !important;
                background-color: transparent !important;
                border: none !important;
                color: var(--ink) !important;
            }

            div[data-testid="stAudioInput"] button:hover {
                background-color: var(--sand) !important;
                color: var(--accent) !important;
            }

            div[data-testid="stAudioInput"] button svg {
                fill: currentColor !important;
                color: currentColor !important;
            }

            /* Clean subtle camera action button */
            div[data-testid="stCameraInput"] button {
                border-radius: 10px !important;
                background-color: var(--paper) !important;
                color: var(--ink) !important;
                border: 1px solid rgba(31, 26, 23, 0.18) !important;
                box-shadow: none !important;
            }

            div[data-testid="stCameraInput"] button:hover {
                background-color: var(--sand) !important;
                border-color: var(--accent) !important;
                color: var(--accent) !important;
            }

            div[data-testid="stCameraInput"] button * {
                color: inherit !important;
            }

            /* Form inputs, labels & selectboxes (force warm light palette even in OS dark mode) */
            label,
            label p,
            div[data-testid="stWidgetLabel"],
            div[data-testid="stWidgetLabel"] p {
                color: var(--ink) !important;
                font-weight: 500 !important;
            }

            div[data-baseweb="input"],
            div[data-baseweb="base-input"],
            div[data-baseweb="input"] > div,
            div[data-baseweb="select"] > div,
            textarea {
                background-color: var(--paper) !important;
                border-color: rgba(31, 26, 23, 0.18) !important;
                border-radius: 10px !important;
                color: var(--ink) !important;
            }

            div[data-baseweb="input"] input,
            div[data-baseweb="base-input"] input,
            textarea {
                background-color: var(--paper) !important;
                color: var(--ink) !important;
                caret-color: var(--accent) !important;
                -webkit-text-fill-color: var(--ink) !important;
            }

            div[data-baseweb="input"] input::placeholder,
            textarea::placeholder {
                color: #8C7F74 !important;
                -webkit-text-fill-color: #8C7F74 !important;
            }

            div[data-baseweb="input"] > div:focus-within,
            div[data-baseweb="select"] > div:focus-within,
            textarea:focus {
                border-color: var(--accent) !important;
                box-shadow: 0 0 0 2px rgba(184, 93, 59, 0.18) !important;
            }

            /* Dialogs / Modals */
            div[data-testid="stDialog"] [role="dialog"] {
                background-color: var(--paper) !important;
                border: 1px solid var(--line) !important;
                border-radius: 20px !important;
            }

            /* Dataframes / Tables */
            div[data-testid="stDataFrame"] {
                border: 1px solid var(--line) !important;
                border-radius: 12px !important;
                overflow: hidden !important;
                background-color: var(--paper) !important;
            }

            /* Subtle alert boxes */
            div[data-testid="stAlert"] {
                border-radius: 12px !important;
                border: 1px solid var(--line) !important;
            }
        </style>
    """, unsafe_allow_html=True)
