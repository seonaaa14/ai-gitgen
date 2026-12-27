import re

MAX_FILES = 10
MAX_LINES = 200

PATTERNS = [
    (r"\b(?:sk-|ghp_|AKIA)[A-Za-z0-9_-]{10,}", "[MASKED]"),
    (r"[\w.+-]+@[\w-]+\.[\w.-]+", "[MASKED]"),
    (r"\b01\d-?\d{3,4}-?\d{4}\b", "[MASKED]"),
    (r"""(?i)((?:api_?key|password|secret|token)\w*["']?\s*[:=]\s*["'])(?!\[)[^"']+""", r"\1[MASKED]"),
]

def apply_safe_mode(diff):
    count = 0
    for pattern, replacement in PATTERNS:
        diff, n = re.subn(pattern, replacement, diff)
        count += n
    print(f"[SAFE] 민감정보 {count}건을 가렸습니다.")

    files = [f for f in re.split(r"(?m)^(?=diff --git )", diff) if f.strip()]
    if len(files) > MAX_FILES:
        print(f"[SAFE] {len(files)}개 파일 중 {MAX_FILES}개만 보냅니다.")
    lines = "".join(files[:MAX_FILES]).splitlines()
    if len(lines) > MAX_LINES:
        print(f"[SAFE] {len(lines)}줄 중 {MAX_LINES}줄만 보냅니다.")
    return "\n".join(lines[:MAX_LINES])

if __name__ == "__main__":
    sample = '''key = "sk-test-abcdef1234567890"
password = "hello1234"
email: test@example.com'''
    print(apply_safe_mode(sample))