COMMIT_RECOMMENDED = 50
COMMIT_MAX = 72
PR_TITLE_MAX = 80
SECTIONS = ["Why", "What", "How to Test"]

def split_message(text):
    lines = text.strip().splitlines()
    if lines and lines[0].startswith("```"):
        lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
    title, _, body = "\n".join(lines).strip().partition("\n")
    return title.lstrip("# ").strip(), body.strip()

def shorten(title, limit):
    if len(title) <= limit:
        return title
    print(f"[WARN] 제목이 {limit}자를 넘어 줄였습니다.")
    return title[:limit - 1].rstrip() + "…"

def has_bullet(lines):
    return any(line.strip().startswith("- ") for line in lines)

def fix_commit(text):
    title, body = split_message(text)
    title = shorten(title, COMMIT_MAX)
    if len(title) > COMMIT_RECOMMENDED:
        print(f"[WARN] 제목이 권장 길이 {COMMIT_RECOMMENDED}자를 넘습니다.")
    if body and not has_bullet(body.splitlines()):
        print("[WARN] 본문에 불릿이 없습니다. 직접 다듬어 주세요.")
    return f"{title}\n\n{body}" if body else title

def fix_pr(text):
    title, body = split_message(text)
    found = {name: [] for name in SECTIONS}
    current = None
    for line in body.splitlines():
        if line.startswith("## "):
            current = next((s for s in SECTIONS if line[3:].startswith(s)), None)
        elif current and line.strip():
            found[current].append(line)

    parts = []
    for name in SECTIONS:
        lines = found[name]
        if not has_bullet(lines):
            print(f"[WARN] {name} 섹션에 불릿이 없어 추가했습니다.")
            lines.append("- (직접 작성해 주세요)")
        parts.append(f"## {name}\n" + "\n".join(lines))
    return shorten(title, PR_TITLE_MAX), "\n\n".join(parts)

if __name__ == "__main__":
    title, body = fix_pr("feat: " + "가" * 100 + "\n\n## Why\n- 이유\n\n## What\n불릿 없음")
    print(title)
    print(body)