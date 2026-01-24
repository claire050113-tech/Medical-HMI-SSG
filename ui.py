# --- ui.py ---
import streamlit as st
from streamlit_autorefresh import st_autorefresh
from logic import CoreLogic


class UIManager:

    # 2-1. 공통 스타일 및 로고
    @staticmethod
    def render_logo():
        st.markdown("""
            <style>
            .top-left-box { position: fixed; top: 60px; left: 40px; display: flex; align-items: flex-end; gap: 10px; z-index: 900; }
            .top-left-text { font-size: 20px; font-weight: 600; white-space: nowrap; }
            </style>
            <div class="top-left-box">
                <img src="https://blog.kakaocdn.net/dna/HuA23/dJMcac2QSol/AAAAAAAAAAAAAAAAAAAAAGlUIRqZhUL6MScXTT7l2OApgX0PVfndvTqu1MblVDf9/img.png?credential=yqXZFxpELC7KVnFOS48ylbz2pIh7yKj8&expires=1769871599&allow_ip=&allow_referer=&signature=YHHhByZaQHtx5V6GVQTrZpHxIJI%3D" width="110">
                <div class="top-left-text">SSG</div>
            </div>
            """, unsafe_allow_html=True)

    @staticmethod
    def render_debug_panel():
        st.markdown("---")
        st.caption("[개발자 모드] 변수 시각화 (확인용)")
        curr = st.session_state.get('current_node', 'start')
        hist = st.session_state.get('history_log', [])
        st.code(f"현재 위치: {curr}\n누적 기록: {hist}", language="python")

    @staticmethod
    def apply_custom_css():
        st.markdown("""<style>div[data-baseweb="input"] { border-radius: 10px; background-color: #F7FAFC; }</style>""", unsafe_allow_html=True)

    @staticmethod
    def page_home():
        count = st_autorefresh(interval=2000, limit=2, key="framer_refresh")
        if count > 0:
            st.session_state.page = 'main_service'
            st.rerun()

        st.title(""); st.title("")
        _, center, _ = st.columns([1, 5, 1])
        with center:
            st.markdown("<h3 style='text-align: center;'>SSG</h3>", unsafe_allow_html=True)
            _, img_mid, _ = st.columns([1, 1, 1])
            with img_mid:
                st.image("https://blog.kakaocdn.net/dna/HuA23/dJMcac2QSol/AAAAAAAAAAAAAAAAAAAAAGlUIRqZhUL6MScXTT7l2OApgX0PVfndvTqu1MblVDf9/img.png?credential=yqXZFxpELC7KVnFOS48ylbz2pIh7yKj8&expires=1769871599&allow_ip=&allow_referer=&signature=YHHhByZaQHtx5V6GVQTrZpHxIJI%3D", use_container_width=True)
            st.markdown("<h3 style='text-align: center;'>증상 기반 진료과 안내 서비스</h3>", unsafe_allow_html=True)

    @staticmethod
    def page_login():
        UIManager.render_logo()
        st.markdown("""
             <style>
             div.stButton button[kind="primary"] {
                 background-color: #3182ce; color: white; width: 100%;
                 border-radius: 10px; border: none; height: 3em; font-weight: bold; font-size: 18px;
             }
             div.stButton button[kind="primary"]:hover { background-color: #2b6cb0; color: white; }
             div.stButton button[kind="secondary"] {
                 background-color: transparent; color: #718096; border: none; box-shadow: none;
                 font-size: 14px; padding: 0; height: auto; margin-bottom: 10px;
             }
             div.stButton button[kind="secondary"]:hover {
                 color: #3182ce; background-color: transparent; text-decoration: underline;
             }
             </style>
             """, unsafe_allow_html=True)
             
        st.title("로그인 하기")
        st.write("")
        col1, col2 = st.columns([1,3])
        with col1:
             st.write(""); st.write("")
             st.markdown("#### 아이디")
             st.write(""); st.write("")
             st.markdown("#### 비밀번호")
        with col2:
             user_id_input = st.text_input("", placeholder="ㅣ입력하기", key="login_id_input")
             user_pw_input = st.text_input("", placeholder="ㅣ입력하기", type="password", key="login_pw_input")
         
        st.write("")
        _, center, _ = st.columns([1,1,1])
        with center:
            if st.button("회원가입하기", type="secondary"):
                st.session_state.page = 'signup'
                st.rerun()
            st.write("")
            if st.button("로그인하기", type="primary"):
                success = CoreLogic.process_login(user_id_input, user_pw_input)
                
                if success: 
                    st.rerun()
                else: 
                     st.markdown(f"""
                        <p style='color: #E53935; font-size: 14px; font-weight: bold; text-align: left; margin-left: 5px; margin-top: -10px;'>
                            정보가 틀렸습니다!
                        </p>
                        """, unsafe_allow_html=True)
    @staticmethod
    def page_dashboard():
        UIManager.render_logo()
        st.write("")
        col1, col2 = st.columns([3,2])
        with col1:
             st.write(""); st.write("")
             if "login_name" in st.session_state: st.title(f"{st.session_state.login_name}님!")
             elif "login_id" in st.session_state: st.title(f"{st.session_state.login_id}님!")
             else: st.title("방문자님!")
             st.title("반가워요!")
        with col2:
             st.image("https://blog.kakaocdn.net/dna/d33LxE/dJMcaaD0drA/AAAAAAAAAAAAAAAAAAAAAAj2qNroaovuYu-iX4hz6CHEzeyI5J46TdIK0sbEJos6/img.png?credential=yqXZFxpELC7KVnFOS48ylbz2pIh7yKj8&expires=1769871599&allow_ip=&allow_referer=&signature=0R4p47XK5cORAqfCjyQQoMZpVJw%3D", width= 200)

        st.markdown("""<style>div.stButton > button { background-color: #90CAF9; color: #000000; width: 300%; border-radius: 10px; height: 50px; font-size: 20px; font-weight: bold; border: none; } div.stButton > button:hover { background-color: #64B5F6; color: #000000; }</style>""", unsafe_allow_html=True)
         
        if st.button("검사시작하기 >"):
             st.session_state.page = 'alive'
             st.rerun()
        st.write("")
        st.subheader("SSG 200% 활용하기!")
        st.image("https://blog.kakaocdn.net/dna/J6C9W/dJMcabQtM9a/AAAAAAAAAAAAAAAAAAAAAEU6-mGciW8LNj4igEn5YJUZwGYoV4e_21ElQREA6vrw/img.png?credential=yqXZFxpELC7KVnFOS48ylbz2pIh7yKj8&expires=1769871599&allow_ip=&allow_referer=&signature=dTaUzcQrXX2%2BdTfmLwh3iC6Jj14%3D", width = 800)

    @staticmethod
    def page_gumsa():
        UIManager.render_logo()
        st.markdown("""<style>div.stButton > button { width: 100% !important; margin-left: 0 !important; margin-bottom: 10px; background-color: #E2E8F0; color: #2D3748; border-radius: 15px; height: 3.5em; } div.stButton > button:hover { background-color: #3182ce; color: white; }</style>""", unsafe_allow_html=True)
        st.write(""); st.write("")
     
        # 1. 데이터(Logic)로부터 현재 노드 정보 가져오기
        current_id = st.session_state.get('current_node', 'start')
        node_data = CoreLogic.GUMSA_DATA.get(current_id)

        if not node_data:
            st.error("데이터를 불러올 수 없습니다.")
            if st.button("홈으로"): CoreLogic.reset_gumsa(); st.rerun()

        # 2. 결과 페이지인 경우
        elif node_data.get('is_result'):
            st.title("검사결과")
            def result_badge(text):
                return f"""<div style="background-color: #90CAF9; color: black; padding: 10px; border-radius: 10px; font-weight: bold; text-align: center;">{text}</div>"""
            
            c1, c2 = st.columns([1, 3])
            with c1: st.subheader("병명"); st.write(""); st.subheader("추천 진료과")
            with c2: 
                st.markdown(result_badge(node_data['result_title']), unsafe_allow_html=True)
                st.write("")
                st.markdown(result_badge(node_data['department']), unsafe_allow_html=True)
            left, center, right = st.columns([3,2,2])
            with center:
                if st.button("끝내기"): CoreLogic.reset_gumsa(); st.rerun()

        # 3. 질문 페이지인 경우
        else:
            st.title("검사 중...")
            st.markdown(f"### {node_data['question']}")
            
            # [중요] 데이터에 정의된 options 개수만큼 버튼을 자동으로 만듦
            options = node_data.get('options', {})
            for label, next_node in options.items():
                if st.button(label):
                    CoreLogic.next_gumsa_step(label, next_node)
                    st.rerun()

            # 진행바 표시
            depth = len(st.session_state.get('history_log', []))
            st.progress(min(depth * 15, 100))
        
        UIManager.render_debug_panel()

    @staticmethod
    def page_signup():
        UIManager.render_logo()
        st.title("회원가입 하기"); st.write("")
        st.markdown("""<style>div.stButton > button { background-color: #3182ce; color: white; width: 100%; border-radius: 10px; border: none; height: 3em; font-weight: bold; } div[data-baseweb="input"] { border-radius: 10px; background-color: #F7FAFC; }</style>""", unsafe_allow_html=True)

        c1, c2 = st.columns([1, 3])
        with c1: st.write(""); st.write(""); st.markdown("##### 이름", unsafe_allow_html=True)
        with c2: new_name = st.text_input("", placeholder="ㅣ입력하기", key="new_name")

        c1, c2 = st.columns([1, 3])
        with c1: st.write(""); st.write(""); st.markdown("##### 전화번호", unsafe_allow_html=True)
        with c2: new_phone = st.text_input("", placeholder="ㅣ 010-0000-0000", key="new_phone")

        c1, c2 = st.columns([1, 3])
        with c1: st.write(""); st.write(""); st.markdown("##### 생년월일", unsafe_allow_html=True)
        with c2: new_birth = st.text_input("", placeholder="ㅣ 0000.00.00", key="new_birth")

        c1, c2 = st.columns([1, 3])
        with c1: st.write(""); st.write(""); st.write(""); st.markdown("##### 아이디", unsafe_allow_html=True)
        with c2:
            sub_c1, sub_c2 = st.columns([3, 1])
            with sub_c1:
                 st.write(""); new_id = st.text_input("", placeholder="ㅣ 입력하기", key="new_id")
                 id_msg_container = st.empty()
            with sub_c2:
                 st.write(""); st.markdown("""<style>div.stButton > button { font-size: 14px; }</style>""", unsafe_allow_html=True)
                 if st.button("중복확인"):
                    result = CoreLogic.check_id_duplication(new_id)
                    st.session_state.id_check_result = result
            if "id_check_result" in st.session_state:
                res = st.session_state.id_check_result
                if res == "fail": id_msg_container.markdown("<p style='color: #E53935; font-size: 12px; margin-top: 5px; font-weight: bold;'> 이미 사용 중입니다.</p>", unsafe_allow_html=True)
                elif res == "empty": id_msg_container.markdown("<p style='color: #FB8C00; font-size: 12px; margin-top: 5px; font-weight: bold;'> 아이디를 입력해주세요.</p>", unsafe_allow_html=True)
                elif res == "success": id_msg_container.markdown("<p style='color: #43A047; font-size: 12px; margin-top: 5px; font-weight: bold;'> 사용 가능합니다.</p>", unsafe_allow_html=True)

        c1, c2 = st.columns([1, 3])
        with c1: st.write(""); st.write(""); st.markdown("##### 비밀번호", unsafe_allow_html=True)
        with c2: new_pw = st.text_input("", placeholder="ㅣ 입력하기", type="password", key="new_pw")

        st.write(""); st.write("")
        st.markdown("""<style>div.stButton > button { font-size: 18px; }</style>""", unsafe_allow_html=True)
        
        _, center, _ = st.columns([6,6,6])
        with center:
            
            if st.button("회원가입 완료"):
                
                result = CoreLogic.process_signup(new_id, new_pw, new_name, new_phone, new_birth)
                
                if result == "success":
                    st.success("회원가입 성공!")
                    st.rerun()
                
                def show_error(text):
                    st.markdown(f"<p style='color: #E53935; font-size: 14px; font-weight: bold; text-align: center;'>{text}</p>", unsafe_allow_html=True)
                if result == "name_error":
                    show_error("정보를 확인하세요")
                elif result == "phone_error":
                    show_error("정보를 확인하세요") 
                elif result == "birth_error":
                    show_error("정보를 확인하세요")
                elif result == "empty_error":
                    show_error("정보를 확인하세요")