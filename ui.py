# --- ui.py ---
from pathlib import Path

import streamlit as st
from streamlit_autorefresh import st_autorefresh

from logic import CoreLogic

ASSETS = Path(__file__).parent / "assets"
LOGO = ASSETS / "logo.png"
CHARACTER = ASSETS / "character.png"
GUIDE = ASSETS / "guide.png"

# [수정] 화면마다 따로 넣던 버튼 CSS가 서로 덮어쓰던 문제 → 스타일을 한 곳에 모으고,
# 버튼마다 key를 주어 해당 버튼에만 적용 (Streamlit이 key로 st-key-<key> 클래스를 붙임)
GLOBAL_CSS = """
<style>
div[data-baseweb="input"] { border-radius: 10px; background-color: #F7FAFC; }

/* 파란 주 버튼: 로그인, 회원가입 완료 */
.st-key-btn_login button, .st-key-btn_signup_done button {
    background-color: #3182ce; color: white; width: 100%; border-radius: 10px;
    border: none; height: 3em; font-weight: bold; font-size: 18px; }
.st-key-btn_login button:hover, .st-key-btn_signup_done button:hover { background-color: #2b6cb0; color: white; }

/* 글자형 버튼: 회원가입하기, 로그아웃 */
.st-key-btn_go_signup button, .st-key-btn_logout button, .st-key-btn_back_login button {
    background: transparent; color: #718096; border: none; box-shadow: none; font-size: 14px; }
.st-key-btn_go_signup button:hover, .st-key-btn_logout button:hover, .st-key-btn_back_login button:hover {
    color: #3182ce; text-decoration: underline; background: transparent; }

/* 검사 시작 */
.st-key-btn_start button { background-color: #90CAF9; color: #000; width: 100%;
    border-radius: 10px; height: 50px; font-size: 20px; font-weight: bold; border: none; }
.st-key-btn_start button:hover { background-color: #64B5F6; color: #000; }

/* 문진 선택지 */
.st-key-options button { width: 100%; margin-bottom: 6px; background-color: #E2E8F0;
    color: #2D3748; border-radius: 15px; height: 3.5em; border: none; }
.st-key-options button:hover { background-color: #3182ce; color: white; }

.result-badge { background-color: #90CAF9; color: black; padding: 10px; border-radius: 10px;
    font-weight: bold; text-align: center; }
.err { color: #E53935; font-size: 14px; font-weight: bold; }
</style>
"""

SIGNUP_ERRORS = {
    "empty_error": "이름, 아이디, 비밀번호를 모두 입력해 주세요.",
    "dup_error": "이미 사용 중인 아이디입니다.",
    "name_error": "이름은 2자 이상 입력해 주세요.",
    "phone_error": "전화번호 11자리를 입력해 주세요. (예: 010-1234-5678)",
    "birth_error": "생년월일 8자리를 입력해 주세요. (예: 2004.01.01)",
}


class UIManager:

    # ── 공통 ─────────────────────────────────────────────────
    @staticmethod
    def apply_custom_css():
        st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

    @staticmethod
    def show_image(path: Path, width=None, caption_if_missing=""):
        """[수정] 만료되는 외부 CDN 링크 대신 레포의 assets 폴더 이미지 사용. 파일이 없으면 안내 문구 표시."""
        if path.exists():
            if width:
                st.image(str(path), width=width)
            else:
                st.image(str(path), width="stretch")
        elif caption_if_missing:
            st.caption(caption_if_missing)

    @staticmethod
    def render_logo():
        c1, c2 = st.columns([1, 8])
        with c1:
            UIManager.show_image(LOGO, width=60)
        with c2:
            st.markdown("<div style='font-size:20px;font-weight:600;padding-top:14px;'>SSG</div>",
                        unsafe_allow_html=True)

    @staticmethod
    def render_debug_panel():
        # [수정] 개발자 패널은 주소 뒤에 ?debug=1 을 붙였을 때만 표시
        if st.query_params.get("debug") != "1":
            return
        st.markdown("---")
        st.caption("[개발자 모드] 변수 시각화")
        st.code(f"현재 위치: {st.session_state.current_node}\n누적 기록: {st.session_state.history_log}",
                language="python")

    @staticmethod
    def labeled_input(label, key, placeholder="ㅣ 입력하기", password=False):
        # [수정] 빈 label("") 경고 제거: 라벨은 주되 화면에서는 숨김
        c1, c2 = st.columns([1, 3], vertical_alignment="center")
        with c1:
            st.markdown(f"##### {label}")
        with c2:
            return st.text_input(label, placeholder=placeholder, key=key,
                                 type="password" if password else "default",
                                 label_visibility="collapsed")

    # ── 화면 ─────────────────────────────────────────────────
    @staticmethod
    def page_home():
        count = st_autorefresh(interval=2000, limit=2, key="framer_refresh")
        if count > 0:
            st.session_state.page = "main_service"
            st.rerun()

        st.write(""); st.write("")
        _, center, _ = st.columns([1, 5, 1])
        with center:
            st.markdown("<h3 style='text-align:center;'>SSG</h3>", unsafe_allow_html=True)
            _, img_mid, _ = st.columns([1, 1, 1])
            with img_mid:
                UIManager.show_image(LOGO)
            st.markdown("<h3 style='text-align:center;'>증상 기반 진료과 안내 서비스</h3>", unsafe_allow_html=True)

    @staticmethod
    def page_login():
        UIManager.render_logo()
        st.title("로그인 하기")
        if st.session_state.flash:
            st.success(st.session_state.flash)
            st.session_state.flash = None

        user_id = UIManager.labeled_input("아이디", "login_id_input")
        user_pw = UIManager.labeled_input("비밀번호", "login_pw_input", password=True)

        st.write("")
        _, center, _ = st.columns([1, 1, 1])
        with center:
            if st.button("회원가입하기", key="btn_go_signup"):
                st.session_state.page = "signup"
                st.rerun()
            if st.button("로그인하기", key="btn_login", width="stretch"):
                if CoreLogic.process_login(user_id, user_pw):
                    st.rerun()
                st.markdown("<p class='err'>아이디 또는 비밀번호가 틀렸습니다.</p>", unsafe_allow_html=True)

    @staticmethod
    def page_dashboard():
        UIManager.render_logo()
        col1, col2 = st.columns([3, 2])
        with col1:
            st.write("")
            name = st.session_state.get("login_name") or st.session_state.get("login_id") or "방문자"
            st.title(f"{name}님!")
            st.title("반가워요!")
        with col2:
            UIManager.show_image(CHARACTER, width=200)

        # [수정] 기존 width: 300% 로 버튼이 화면 밖으로 넘치던 문제 수정
        if st.button("검사시작하기 >", key="btn_start", width="stretch"):
            CoreLogic.reset_gumsa()
            st.session_state.page = "alive"
            st.rerun()

        st.write("")
        st.subheader("SSG 200% 활용하기!")
        UIManager.show_image(GUIDE, caption_if_missing="(assets/guide.png 이미지를 넣으면 이용 안내가 표시됩니다)")
        if st.button("로그아웃", key="btn_logout"):
            CoreLogic.logout()
            st.rerun()

    @staticmethod
    def page_gumsa():
        UIManager.render_logo()
        node = CoreLogic.GUMSA_DATA.get(st.session_state.current_node)

        if not node:
            st.error("데이터를 불러올 수 없습니다.")
            if st.button("홈으로", key="btn_home"):
                CoreLogic.reset_gumsa(); st.rerun()

        elif node.get("is_result"):
            st.title("검사결과")
            c1, c2 = st.columns([1, 3])
            with c1:
                st.subheader("병명"); st.write(""); st.subheader("추천 진료과")
            with c2:
                st.markdown(f"<div class='result-badge'>{node['result_title']}</div>", unsafe_allow_html=True)
                st.write("")
                st.markdown(f"<div class='result-badge'>{node['department']}</div>", unsafe_allow_html=True)
            st.caption("이 결과는 참고용 안내이며 의학적 진단이 아닙니다. 증상이 심하거나 응급이 의심되면 즉시 119 또는 응급실을 이용하세요.")
            st.progress(1.0)
            _, center, _ = st.columns([3, 2, 2])
            with center:
                if st.button("끝내기", key="btn_finish"):
                    CoreLogic.reset_gumsa(); st.rerun()

        else:
            st.title("검사 중...")
            st.markdown(f"### {node['question']}")
            with st.container(key="options"):
                # 데이터에 정의된 options 개수만큼 버튼을 자동 생성
                for i, (label, next_node) in enumerate(node.get("options", {}).items()):
                    if st.button(label, key=f"opt_{i}", width="stretch"):
                        CoreLogic.next_gumsa_step(label, next_node)
                        st.rerun()
            st.progress(CoreLogic.progress())
            if st.session_state.history_log and st.button("< 이전 질문", key="btn_prev"):
                CoreLogic.prev_gumsa_step(); st.rerun()

        UIManager.render_debug_panel()

    @staticmethod
    def page_signup():
        UIManager.render_logo()
        st.title("회원가입 하기")

        new_name = UIManager.labeled_input("이름", "new_name")
        new_phone = UIManager.labeled_input("전화번호", "new_phone", "ㅣ 010-0000-0000")
        new_birth = UIManager.labeled_input("생년월일", "new_birth", "ㅣ 0000.00.00")

        c1, c2, c3 = st.columns([1, 2.2, 0.8], vertical_alignment="center")
        with c1:
            st.markdown("##### 아이디")
        with c2:
            new_id = st.text_input("아이디", placeholder="ㅣ 입력하기", key="new_id", label_visibility="collapsed")
        with c3:
            if st.button("중복확인", key="btn_dup"):
                st.session_state.id_check_result = CoreLogic.check_id_duplication(new_id)
        res = st.session_state.get("id_check_result")
        msg = {"fail": ("#E53935", "이미 사용 중입니다."), "empty": ("#FB8C00", "아이디를 입력해주세요."),
               "success": ("#43A047", "사용 가능합니다.")}.get(res)
        if msg:
            st.markdown(f"<p style='color:{msg[0]};font-size:12px;font-weight:bold;'>{msg[1]}</p>", unsafe_allow_html=True)

        new_pw = UIManager.labeled_input("비밀번호", "new_pw", password=True)

        st.write("")
        _, center, _ = st.columns([1, 1, 1])
        with center:
            if st.button("회원가입 완료", key="btn_signup_done", width="stretch"):
                result = CoreLogic.process_signup(new_id, new_pw, new_name, new_phone, new_birth)
                if result == "success":
                    st.rerun()
                # [수정] 모든 오류가 '정보를 확인하세요'로 같던 것을 원인별 메시지로 구분
                st.markdown(f"<p class='err' style='text-align:center;'>{SIGNUP_ERRORS[result]}</p>",
                            unsafe_allow_html=True)
            if st.button("로그인으로 돌아가기", key="btn_back_login"):
                st.session_state.page = "main_service"; st.rerun()
