# --- tree_check.py ---
# 문진 트리 구조 검사기. 트리를 수정할 때마다 실행:  python tree_check.py
# 검사 항목
#   1) 모든 선택지가 실제로 존재하는 노드를 가리키는가 (끊어진 연결)
#   2) start에서 모든 노드에 도달할 수 있는가 (도달 불가 노드)
#   3) 질문 노드의 선택지가 2개 이상인가 (선택지 하나뿐인 질문)
#   4) 결과 노드에 병명·진료과가 있는가
#   5) 순환(같은 노드로 되돌아오는 경로)이 없는가
# 이 파일은 전력 HMI 프로젝트의 진단 트리 검사에도 그대로 재사용할 수 있다.

from collections import deque


def check_tree(tree: dict, start: str = "start", result_fields=("result_title", "department")) -> list[str]:
    errors = []
    if start not in tree:
        return [f"시작 노드 '{start}'가 없음"]

    for nid, node in tree.items():
        if node.get("is_result"):
            for f in result_fields:
                if not node.get(f):
                    errors.append(f"[결과 정보 누락] {nid}: '{f}' 없음")
            continue
        opts = node.get("options", {})
        if len(opts) < 2:
            errors.append(f"[선택지 부족] {nid}: 선택지 {len(opts)}개")
        for label, nxt in opts.items():
            if nxt not in tree:
                errors.append(f"[끊어진 연결] {nid} --'{label}'--> {nxt} (없는 노드)")

    seen, q = {start}, deque([start])
    while q:
        nid = q.popleft()
        for nxt in tree[nid].get("options", {}).values():
            if nxt in tree and nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    for nid in tree:
        if nid not in seen:
            errors.append(f"[도달 불가] {nid}")

    state = {}

    def dfs(nid, path):
        state[nid] = 1
        for nxt in tree[nid].get("options", {}).values():
            if nxt not in tree:
                continue
            if state.get(nxt) == 1:
                errors.append(f"[순환] {' → '.join(path + [nxt])}")
            elif nxt not in state:
                dfs(nxt, path + [nxt])
        state[nid] = 2

    dfs(start, [start])
    return errors


def remaining_depth(tree: dict, node_id: str, _memo=None) -> int:
    """현재 노드에서 결과까지 남은 질문 수의 최댓값 (진행바 계산용)."""
    if _memo is None:
        _memo = {}
    if node_id in _memo:
        return _memo[node_id]
    node = tree.get(node_id)
    if node is None or node.get("is_result"):
        return 0
    nexts = [n for n in node.get("options", {}).values() if n in tree]
    d = 1 + max((remaining_depth(tree, n, _memo) for n in nexts), default=0)
    _memo[node_id] = d
    return d


if __name__ == "__main__":
    from data import GUMSA_DATA

    errs = check_tree(GUMSA_DATA)
    n_q = sum(1 for v in GUMSA_DATA.values() if not v.get("is_result"))
    n_r = len(GUMSA_DATA) - n_q
    print(f"노드 {len(GUMSA_DATA)}개 (질문 {n_q}, 결과 {n_r}), 최대 질문 수 {remaining_depth(GUMSA_DATA, 'start')}")
    if errs:
        print("문제 발견:")
        for e in errs:
            print("  -", e)
        raise SystemExit(1)
    print("트리 구조 이상 없음")
