# --- data.py ---
# 문진 트리 데이터. 노드 ID → 노드 정보.
#  - 질문 노드: question, options{버튼 문구: 다음 노드 ID}, is_result=False
#  - 결과 노드: result_title, department, is_result=True
# 트리를 고친 뒤에는 `python tree_check.py`로 구조를 검사할 것.

GUMSA_DATA = {
    "start": {
        "question": "어디가 가장 불편하신가요?",
        "options": {
            "기침, 발열, 전신 증상이 주로 있음": "respiratory_start",
            "복부 또는 몸 안쪽 통증이 주로 있음": "abdominal_start",
            "두통, 어지럼, 신경 이상 증상이 주로 있음": "neuro_start",
        },
        "is_result": False,
    },

    # ── 호흡기·전신 ─────────────────────────────────────────
    "respiratory_start": {
        "question": "기침이나 가래 증상이 있나요?",
        "options": {"네": "respiratory_fever_check", "아니요": "respiratory_no_cough"},
        "is_result": False,
    },
    "respiratory_fever_check": {
        "question": "발열이 동반됩니까?",
        # [수정] '아니요' 선택지가 없어 진행이 막히던 문제 → 기침 지속 기간 질문으로 연결
        "options": {"네": "respiratory_high_symptom", "아니요": "respiratory_duration"},
        "is_result": False,
    },
    "respiratory_high_symptom": {
        "question": "갑작스럽게 고열과 심한 몸살 증상이 함께 나타났습니까?",
        "options": {"네": "result_flu", "아니요": "result_pneumonia"},
        "is_result": False,
    },
    # [수정] 기존에는 어떤 노드도 이 질문을 가리키지 않아 기관지염·감기 결과에 도달할 수 없었음
    "respiratory_duration": {
        "question": "기침이 1주 이상 지속되고 있나요?",
        "options": {"네": "result_bronchitis", "아니요": "result_cold"},
        "is_result": False,
    },
    "respiratory_no_cough": {
        "question": "속쓰림이나 상복부 불편감이 있나요?",
        "options": {"네": "result_gastritis", "아니요": "result_cold_simple"},
        "is_result": False,
    },

    # ── 복부 ────────────────────────────────────────────────
    "abdominal_start": {
        "question": "통증이 오른쪽 아랫배에 가깝습니까?",
        "options": {"네": "result_appendicitis", "아니요": "abdominal_diarrhea"},
        "is_result": False,
    },
    "abdominal_diarrhea": {
        "question": "설사 증상이 동반되나요?",
        "options": {"네": "result_enteritis", "아니요": "abdominal_location"},
        "is_result": False,
    },
    "abdominal_location": {
        "question": "통증이 오른쪽 윗배 또는 명치 부위인가요?",
        "options": {"네": "abdominal_meal", "아니요": "result_pancreatitis"},
        "is_result": False,
    },
    "abdominal_meal": {
        "question": "식사 후 통증이 심해지나요?",
        "options": {"네": "result_gallstones", "아니요": "result_cholecystitis"},
        "is_result": False,
    },

    # ── 신경 ────────────────────────────────────────────────
    "neuro_start": {
        "question": "머리를 조이는 듯한 통증인가요?",
        "options": {"네": "result_tension_headache", "아니요": "neuro_posture"},
        "is_result": False,
    },
    "neuro_posture": {
        "question": "자세를 바꿀 때 어지럼증이 심해지나요?",
        "options": {"네": "result_otolithiasis", "아니요": "neuro_chronic"},
        "is_result": False,
    },
    "neuro_chronic": {
        "question": "증상이 반복되거나 오래 지속되나요?",
        "options": {"네": "neuro_stroke_check", "아니요": "result_migraine"},
        "is_result": False,
    },
    "neuro_stroke_check": {
        "question": "팔다리 힘 빠짐이나 말이 어눌해졌나요?",
        # [수정] '아니요' 선택지 추가 → 기존에 연결되지 않던 신경외과 결과로 연결 (원래 의도 확인 필요)
        "options": {"네": "result_stroke", "아니요": "result_brain_hemorrhage"},
        "is_result": False,
    },

    # ── 결과 ────────────────────────────────────────────────
    "result_flu": {"is_result": True, "result_title": "독감 (인플루엔자)", "department": "내과"},
    "result_pneumonia": {"is_result": True, "result_title": "폐렴", "department": "호흡기내과"},
    "result_cold": {"is_result": True, "result_title": "감기", "department": "내과"},
    "result_bronchitis": {"is_result": True, "result_title": "기관지염", "department": "내과"},
    "result_gastritis": {"is_result": True, "result_title": "위염", "department": "내과"},
    "result_cold_simple": {"is_result": True, "result_title": "감기", "department": "내과"},
    "result_appendicitis": {"is_result": True, "result_title": "충수염 (맹장염)", "department": "외과 (응급)"},
    # [수정] '외과/내과' → 장염은 일반적으로 내과(소화기내과) 진료
    "result_enteritis": {"is_result": True, "result_title": "장염", "department": "내과 (소화기내과)"},
    "result_pancreatitis": {"is_result": True, "result_title": "췌장염", "department": "소화기내과"},
    "result_gallstones": {"is_result": True, "result_title": "담석증", "department": "간담췌외과"},
    "result_cholecystitis": {"is_result": True, "result_title": "담낭염", "department": "간담췌외과"},
    "result_tension_headache": {"is_result": True, "result_title": "긴장형 두통", "department": "신경과"},
    "result_otolithiasis": {"is_result": True, "result_title": "이석증", "department": "신경과/이비인후과"},
    "result_migraine": {"is_result": True, "result_title": "편두통", "department": "신경과"},
    "result_stroke": {"is_result": True, "result_title": "뇌졸중 (중풍)", "department": "신경과 (응급)"},
    "result_brain_hemorrhage": {"is_result": True, "result_title": "뇌출혈/뇌종양 의심", "department": "신경외과"},
}
