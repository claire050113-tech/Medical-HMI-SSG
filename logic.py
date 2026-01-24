import streamlit as st
import data

class CoreLogic:
    GUMSA_DATA = data.GUMSA_DATA

    @staticmethod
    def init_session():
        if 'users_db' not in st.session_state:
            st.session_state.users_db = {"test": {"pw": "1234", "name": "테스트", "phone": "010-0000-0000"}}
        if 'page' not in st.session_state: st.session_state.page = 'home'
        if 'current_node' not in st.session_state: st.session_state.current_node = 'start'
        if 'history_log' not in st.session_state: st.session_state.history_log = []

    @staticmethod
    def process_login(user_id, user_pw):
        db = st.session_state.users_db
        if user_id in db and db[user_id]["pw"] == user_pw:
            st.session_state.login_id = user_id
            st.session_state.login_name = db[user_id]["name"]
            st.session_state.page = 'dashboard'
            return True
        return False

    @staticmethod
    def check_id_duplication(new_id):
        if new_id in st.session_state.users_db: return "fail"
        elif new_id == "": return "empty"
        return "success"

    @staticmethod
    def process_signup(new_id, new_pw, new_name, new_phone, new_birth):
        if not new_id or not new_pw or not new_name:
            return "empty_error"
        
        if len(new_name) < 2:
            return "name_error"
        
        pure_phone = ''.join(filter(str.isdigit, new_phone))
        if len(pure_phone) != 11:
            return "phone_error"
        
        pure_birth = ''.join(filter(str.isdigit, new_birth))
        if len(pure_birth) != 8:
            return "birth_error"

        st.session_state.users_db[new_id] = {
            "pw": new_pw, 
            "name": new_name, 
            "phone": pure_phone, 
            "birth": pure_birth
        }
        st.session_state.page = 'main_service'
        return "success"
        

    @staticmethod
    def next_gumsa_step(label, next_node):
        st.session_state.history_log.append(label)
        st.session_state.current_node = next_node

    @staticmethod
    def reset_gumsa():
        st.session_state.current_node = 'start'
        st.session_state.history_log = []
        st.session_state.page = 'dashboard'