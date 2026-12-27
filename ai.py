import os
import requests

def get_env(name):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"{name} 환경변수가 설정되지 않았습니다.")
    return value

def ask_ai(prompt, model=None, temperature=None, max_tokens=2048):
    key = get_env("AI_API_KEY")
    base_url = get_env("AI_BASE_URL").rstrip("/").removesuffix("/v1")

    headers = {
        "Authorization": f"Bearer {key}",
        "anthropic-version": "2023-06-01",
    }
    body = {
        "model": model or get_env("AI_MODEL"),
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }
    if temperature is not None:
        body["temperature"] = temperature

    try:
        res = requests.post(f"{base_url}/v1/messages", headers=headers, json=body, timeout=60)
    except requests.RequestException as e:
        raise RuntimeError(f"네트워크 오류: {e}")

    if res.status_code != 200:
        raise RuntimeError(f"API 오류 {res.status_code}: {res.text}")

    try:
        blocks = res.json()["content"]
        text = "".join(b["text"] for b in blocks if b["type"] == "text")
    except (ValueError, KeyError, TypeError):
        raise RuntimeError("AI 응답 형식이 예상과 다릅니다.")
    if not text.strip():
        raise RuntimeError("AI 응답이 비어 있습니다.")
    return text.strip()

if __name__ == "__main__":
    try:
        print(ask_ai("안녕이라고 한마디만 해줘"))
    except RuntimeError as e:
        print(f"[ERROR] {e}")