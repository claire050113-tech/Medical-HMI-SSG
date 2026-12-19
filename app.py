import streamlit as st

from logic import CoreLogic
from ui import UIManager

PAGES = {
    "home": UIManager.page_home,
    "main_service": UIManager.page_login,
    "dashboard": UIManager.page_dashboard,
    "alive": UIManager.page_gumsa,
    "signup": UIManager.page_signup,
}


def main():
    st.set_page_config(page_title="SSG 증상 기반 진료과 안내", page_icon="🩺")
    CoreLogic.init_session()
    UIManager.apply_custom_css()
    PAGES.get(st.session_state.page, UIManager.page_home)()


if __name__ == "__main__":
    main()

