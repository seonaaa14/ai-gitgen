import argparse
from git_tool import get_status, get_diff, get_branch, get_branch_diff
from ai import ask_ai
from validator import fix_commit, fix_pr
from safety import apply_safe_mode

COMMIT_PROMPT = """아래 git diff를 읽고 한국어 커밋 메시지를 작성해줘.
- 첫 줄: 'feat: 내용' 형식의 제목 (feat/fix/docs/refactor 중 선택, 50자 이내)
- 둘째 줄은 비우고, 셋째 줄부터 핵심 변경을 '- ' 불릿 1~2개로 요약
- diff에 없는 내용은 지어내지 말고, 커밋 메시지만 출력

"""

PR_PROMPT = """아래 git diff를 읽고 한국어 PR 제목과 본문을 작성해줘.
- 첫 줄: 'feat: 내용' 형식의 제목만 (80자 이내, '#' 붙이지 않기)
- 둘째 줄은 비우고, 셋째 줄부터 아래 세 섹션을 이 순서로 작성
## Why
## What
## How to Test
- 각 섹션에는 '- '로 시작하는 불릿을 1개 이상 작성
- diff에 없는 내용은 지어내지 말고, 제목과 본문만 출력

"""

def request_ai(prompt, diff, args):
    if args.safe_mode:
        diff = apply_safe_mode(diff)
    print("[INFO] AI API 요청 중... (1회 호출)")
    return ask_ai(
        prompt + diff,
        model=args.model,
        temperature=args.temperature,
        max_tokens=args.max_tokens,
    )

def make_commit(args):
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

    message = fix_commit(request_ai(COMMIT_PROMPT, diff, args))
    print("--- Commit Message ---")
    print(message)
    print("----------------------")

def make_pr(args):
    print(f"[INFO] 현재 브랜치: {get_branch()}")
    diff = get_branch_diff()
    if not diff.strip():
        print("[INFO] main 브랜치와 비교해 변경 사항이 없습니다.")
        return
    print(f"[INFO] Git diff 수집 완료: {len(diff.splitlines())}줄")

    title, body = fix_pr(request_ai(PR_PROMPT, diff, args))
    print("--- PR Title ---")
    print(title)
    print()
    print("--- PR Body ---")
    print(body)
    print("---------------")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI 커밋/PR 초안 생성기")
    parser.add_argument("command", choices=["commit", "pr"])
    parser.add_argument("--model", help="모델 이름 (기본값: AI_MODEL 환경변수)")
    parser.add_argument("--temperature", type=float, default=0.3, help="기본값: 0.3")
    parser.add_argument("--max-tokens", type=int, default=2048, help="기본값: 2048")
    parser.add_argument("--safe-mode", action="store_true", help="민감정보를 가리고 전송량을 제한")
    args = parser.parse_args()

    try:
        if args.command == "commit":
            make_commit(args)
        else:
            make_pr(args)
    except RuntimeError as e:
        print(f"[ERROR] {e}")