import streamlit as st
from logic import CoreLogic
from ui import UIManager

def main():
    CoreLogic.init_session()
    page = st.session_state.page
    if page == 'home': UIManager.page_home()
    elif page == 'main_service': UIManager.page_login()
    elif page == 'dashboard': UIManager.page_dashboard()
    elif page == 'alive': UIManager.page_gumsa()
    elif page == 'signup': UIManager.page_signup()

if __name__ == "__main__":
    main()
