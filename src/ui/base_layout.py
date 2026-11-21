import streamlit as st

def style_background_home():
    st.markdown("""
        <style>
                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"] {
                    background-color: #E0E3FF !important;
                    padding: 2.5rem !important;
                    border-radius: 5.0rem !important;
                }
        </style>
    """, unsafe_allow_html=True)

def style_background_dashboard():
    st.markdown("""
        <style>
                .stApp {
                    background: #E0E3FF !important;
                }
        </style>
    """, unsafe_allow_html=True)

def style_base_layout():
    st.markdown("""
        <style>
                
                @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis&display=swap');
                @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
                
                /* Hide Top Bar of Streamlit */
                # #MainMenu, footer, header {
                #     visibility: hidden;
                # }

                .block-container {
                    padding-top: 1.5rem !important;
                }

                h1 {
                    font-family: "Climate Crisis", sans-serif !important;
                    font-size: 3.5rem !important;
                    line-height: 1.0 !important;
                    margin-bottom: 0 !important;
                }

                h2 {
                    font-family: "Climate Crisis", sans-serif !important;
                    font-size: 2rem !important;
                    line-height: 1.0 !important;
                    margin-bottom: 0 !important;
                }

                h3, h4, p {
                    font-family: "Outfit", snas-serif;
                }

                button[kind="primary"] {
                    background-color: #5865F2 !important;
                    border-radius: 105rem !important;
                    color: white !important;
                    padding: 10px 20px !important;
                    border: none !important;
                    transition: transform 0.25s ease-in-out !important;
                }

                button[kind="secondary"] {
                    background-color: #EB459E !important;
                    border-radius: 105rem !important;
                    color: white !important;
                    padding: 10px 20px !important;
                    border: none !important;
                    transition: transform 0.25s ease-in-out !important;
                }

                button[kind="tertiary"] {
                    background-color: black !important;
                    border-radius: 105rem !important;
                    color: white !important;
                    padding: 10px 20px !important;
                    border: none !important;
                    transition: transform 0.25s ease-in-out !important;
                }

                button:hover {
                transform: scale(1.05) !important;
                }

                button[kind="primary"]:hover {
                    background-color: #4D5AE0 !important;
                }

                button[kind="secondary"]:hover {
                    background-color: #E83D97 !important;
                }

                button[kind="tertiary"]:hover {
                    background-color: #1A1A1A !important;
                }

                div[data-testid="stCameraInput"] button {
                background-color: #5865F2 !important;
                color: white !important;
                width: 100% !important;
                border-radius: 0rem !important;
                }

                div[data-testid="stCameraInput"] button:hover {
                    background-color: #4D5AE0 !important;
                    color: white !important;
                }

        </style>
    """, unsafe_allow_html=True)