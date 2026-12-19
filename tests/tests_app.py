# 실행: python -m pytest -q   (프로젝트 폴더에서)
from pathlib import Path
import sys

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from data import GUMSA_DATA  # noqa: E402
from tree_check import check_tree  # noqa: E402

APP = str(ROOT / "app.py")


def start_at(page):
    at = AppTest.from_file(APP, default_timeout=20)
    at.session_state.page = page
    return at.run()


def btn(at, key):
    return next(b for b in at.button if b.key == key)


def login(at, uid="test", pw="1234"):
    at.text_input(key="login_id_input").input(uid)
    at.text_input(key="login_pw_input").input(pw)
    return btn(at, "btn_login").click().run()


def test_tree_is_valid():
    assert check_tree(GUMSA_DATA) == []


def test_login_success_and_fail():
    at = login(start_at("main_service"), pw="wrong")
    assert at.session_state.page == "main_service"
    assert any("틀렸습니다" in m.value for m in at.markdown)
    at = login(at, pw="1234")
    assert at.session_state.page == "dashboard"
    assert not at.exception


def fill_signup(at, uid, name="김철수", phone="010-1234-5678", birth="2004.01.01", pw="pw1"):
    at.text_input(key="new_name").input(name)
    at.text_input(key="new_phone").input(phone)
    at.text_input(key="new_birth").input(birth)
    at.text_input(key="new_id").input(uid)
    at.text_input(key="new_pw").input(pw)
    return btn(at, "btn_signup_done").click().run()


def test_signup_cannot_overwrite_existing_user():
    at = fill_signup(start_at("signup"), "test", pw="hacked")
    assert at.session_state.page == "signup"
    assert any("이미 사용 중" in m.value for m in at.markdown)
    at.session_state.page = "main_service"
    at = login(at.run(), "test", "1234")  # 기존 비밀번호가 그대로 유지되어야 함
    assert at.session_state.page == "dashboard"


def test_signup_success_message_then_login():
    at = fill_signup(start_at("signup"), "newuser")
    assert at.session_state.page == "main_service"
    assert any("회원가입이 완료" in s.value for s in at.success)
    at = login(at, "newuser", "pw1")
    assert at.session_state.page == "dashboard"


def test_signup_specific_error():
    at = fill_signup(start_at("signup"), "u2", phone="010-12")
    assert any("전화번호 11자리" in m.value for m in at.markdown)


def walk(at, labels):
    for label in labels:
        b = next(b for b in at.button if b.label == label)
        at = b.click().run()
        assert not at.exception
    return at


def test_previously_unreachable_paths_now_work():
    at = login(start_at("main_service"))
    at = btn(at, "btn_start").click().run()
    at = walk(at, ["기침, 발열, 전신 증상이 주로 있음", "네", "아니요", "네"])
    assert at.session_state.current_node == "result_bronchitis"
    assert any("기관지염" in m.value for m in at.markdown)
    at = btn(at, "btn_finish").click().run()
    at = btn(at, "btn_start").click().run()
    at = walk(at, ["두통, 어지럼, 신경 이상 증상이 주로 있음", "아니요", "아니요", "네", "아니요"])
    assert at.session_state.current_node == "result_brain_hemorrhage"


def test_every_result_reachable_through_ui():
    """모든 결과 노드를 실제 버튼 클릭으로 끝까지 따라가 본다."""
    paths = []

    def collect(nid, labels):
        node = GUMSA_DATA[nid]
        if node["is_result"]:
            paths.append((labels, nid))
            return
        for lab, nxt in node["options"].items():
            collect(nxt, labels + [lab])

    collect("start", [])
    for labels, target in paths:
        at = start_at("alive")
        at = walk(at, labels)
        assert at.session_state.current_node == target
        assert any(GUMSA_DATA[target]["department"] in m.value for m in at.markdown)


def test_progress_and_back_button():
    at = start_at("alive")
    at = walk(at, ["복부 또는 몸 안쪽 통증이 주로 있음", "아니요"])
    assert at.session_state.current_node == "abdominal_diarrhea"
    at = btn(at, "btn_prev").click().run()
    assert at.session_state.current_node == "abdominal_start"
    assert at.session_state.history_log == ["복부 또는 몸 안쪽 통증이 주로 있음"]


def test_debug_panel_hidden_by_default():
    at = start_at("alive")
    assert not any("현재 위치" in c.value for c in at.code)
