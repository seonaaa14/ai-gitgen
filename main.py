import argparse
from git_tool import get_status, get_diff
from ai import ask_ai

COMMIT_PROMPT = """아래 git diff를 읽고 한국어 커밋 메시지를 작성해줘.
- 첫 줄: 'feat: 내용' 형식의 제목 (feat/fix/docs/refactor 중 선택, 50자 이내)
- 둘째 줄은 비우고, 셋째 줄부터 핵심 변경을 '- ' 불릿 1~2개로 요약
- diff에 없는 내용은 지어내지 말고, 커밋 메시지만 출력

"""

def make_commit():
    status = get_status()
    if not status.strip():
        print("[INFO] 변경 사항이 없습니다.")
        return
    print(f"[INFO] Git status 수집 완료: {len(status.splitlines())}개 항목 변경 감지")

    diff = get_diff()
    if not diff.strip():
        print("[INFO] 새 파일만 있습니다. git add 후 다시 실행하세요.")
        return
    print(f"[INFO] Git diff 수집 완료: {len(diff.splitlines())}줄")

    print("[INFO] AI API 요청 중... (1회 호출)")
    message = ask_ai(COMMIT_PROMPT + diff)
    print("--- Commit Message ---")
    print(message)
    print("----------------------")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["commit"])
    args = parser.parse_args()

    try:
        make_commit()
    except RuntimeError as e:
        print(f"[ERROR] {e}")