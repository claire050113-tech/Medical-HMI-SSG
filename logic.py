# --- logic.py ---
import hashlib
import secrets

import streamlit as st

import data
from tree_check import remaining_depth


def _hash_pw(pw: str, salt: str) -> str:
    return hashlib.sha256((salt + pw).encode("utf-8")).hexdigest()


def _make_user(pw: str, **info) -> dict:
    salt = secrets.token_hex(8)
    return {"salt": salt, "pw_hash": _hash_pw(pw, salt), **info}


class CoreLogic:
    GUMSA_DATA = data.GUMSA_DATA

    @staticmethod
    def init_session():
        ss = st.session_state
        if "users_db" not in ss:
            # 프로토타입: 사용자 정보는 세션에만 저장됨 (새로고침하면 초기화)
            ss.users_db = {"test": _make_user("1234", name="테스트", phone="01000000000", birth="20000101")}
        ss.setdefault("page", "home")
        ss.setdefault("current_node", "start")
        ss.setdefault("history_log", [])
        ss.setdefault("flash", None)  # 다음 화면에 한 번 띄울 안내 메시지

    # ── 로그인 / 회원가입 ───────────────────────────────────
    @staticmethod
    def process_login(user_id, user_pw) -> bool:
        user = st.session_state.users_db.get(user_id)
        if user and secrets.compare_digest(user["pw_hash"], _hash_pw(user_pw, user["salt"])):
            st.session_state.login_id = user_id
            st.session_state.login_name = user["name"]
            st.session_state.page = "dashboard"
            return True
        return False

    @staticmethod
    def check_id_duplication(new_id) -> str:
        if not new_id:
            return "empty"
        if new_id in st.session_state.users_db:
            return "fail"
        return "success"

    @staticmethod
    def process_signup(new_id, new_pw, new_name, new_phone, new_birth) -> str:
        if not new_id or not new_pw or not new_name:
            return "empty_error"
        # [수정] 중복확인을 누르지 않아도 가입 시점에 다시 검사 → 기존 계정 덮어쓰기 방지
        if new_id in st.session_state.users_db:
            return "dup_error"
        if len(new_name) < 2:
            return "name_error"
        pure_phone = "".join(filter(str.isdigit, new_phone))
        if len(pure_phone) != 11:
            return "phone_error"
        pure_birth = "".join(filter(str.isdigit, new_birth))
        if len(pure_birth) != 8:
            return "birth_error"

        st.session_state.users_db[new_id] = _make_user(new_pw, name=new_name, phone=pure_phone, birth=pure_birth)
        # [수정] rerun 뒤에도 보이도록 메시지를 세션에 남겨 로그인 화면에서 표시
        st.session_state.flash = "회원가입이 완료되었습니다. 로그인해 주세요."
        st.session_state.pop("id_check_result", None)
        st.session_state.page = "main_service"
        return "success"

    @staticmethod
    def logout():
        for k in ("login_id", "login_name"):
            st.session_state.pop(k, None)
        CoreLogic.reset_gumsa()
        st.session_state.page = "main_service"

    # ── 문진 진행 ────────────────────────────────────────────
    @staticmethod
    def next_gumsa_step(label, next_node):
        st.session_state.history_log.append(label)
        st.session_state.current_node = next_node

    @staticmethod
    def prev_gumsa_step():
        """이전 질문으로 되돌아가기: 기록을 처음부터 다시 따라가 현재 위치를 복원."""
        hist = st.session_state.history_log[:-1]
        node = "start"
        for label in hist:
            node = CoreLogic.GUMSA_DATA[node]["options"][label]
        st.session_state.history_log = hist
        st.session_state.current_node = node

    @staticmethod
    def reset_gumsa():
        st.session_state.current_node = "start"
        st.session_state.history_log = []
        st.session_state.page = "dashboard"

    @staticmethod
    def progress() -> float:
        """[수정] 남은 질문 수를 트리에서 계산 → 결과 직전에 100%에 가깝게 도달 (기존: 단계×15%, 최대 60%대)."""
        done = len(st.session_state.history_log)
        left = remaining_depth(CoreLogic.GUMSA_DATA, st.session_state.current_node)
        return 1.0 if left == 0 else done / (done + left)
