# AI Git Generator

Git 변경 사항을 읽고 커밋 메시지와 PR 초안을 만들어주는 Python CLI 도구입니다.

## 설치

Python 3.10 이상과 Git이 필요합니다. (아래 명령은 macOS 기준)

```bash
git clone https://github.com/seonaaa14/ai-gitgen.git
cd ai-gitgen
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

## 환경변수 설정

앤트로픽 호환 API를 사용합니다. 키는 코드나 파일에 적지 않습니다.

```bash
export AI_BASE_URL="https://copa.codyssey.kr"
export AI_MODEL="claude-haiku-4"
read -s "AI_API_KEY?키를 붙여넣으세요: " && export AI_API_KEY
```

터미널을 새로 열면 가상환경을 켜고 환경변수를 다시 설정해야 합니다.

## 사용법

Git 프로젝트의 루트 디렉토리에서 실행합니다. 새 파일은 `git add`를 해야 반영됩니다.

```bash
git add .
python main.py commit --safe-mode
python main.py pr --safe-mode
```

- `commit`: 마지막 커밋 이후의 변경으로 커밋 메시지를 만듭니다.
- `pr`: `main` 브랜치와 비교해 PR 제목과 본문을 만듭니다.

| 옵션 | 설명 | 기본값 |
|---|---|---|
| `--model` | 사용할 모델 | `AI_MODEL` 환경변수 |
| `--temperature` | 낮을수록 일정하고 높을수록 다양한 결과 | 0.3 |
| `--max-tokens` | 답변의 최대 길이 | 2048 |
| `--safe-mode` | 민감정보를 가리고 전송량을 제한 | 꺼짐 |

## 출력 예시

### 커밋 메시지

```
[INFO] Git status 수집 완료: 2개 항목 변경 감지
[INFO] Git diff 수집 완료: 120줄
[SAFE] 민감정보 3건을 가렸습니다.
[INFO] AI API 요청 중... (1회 호출)
--- Commit Message ---
feat: AI 요청 로직 리팩토링 및 안전 모드 추가

- request_ai 함수로 AI 호출 로직을 통합하고 safe_mode 옵션 지원
- safety 모듈 추가로 민감정보 마스킹 및 전송량 제한 기능 구현
----------------------
```

### PR 초안 (검토 후 일부 수정)

```
--- PR Title ---
feat: AI 요청 로직 리팩토링 및 안전 모드 추가

--- PR Body ---
## Why
- 민감한 정보가 AI 서비스로 전송될 수 있는 보안 위험 존재
- 사용자가 모델, 온도, 최대 토큰 등 AI 파라미터를 제어할 수 없음

## What
- `request_ai()` 함수를 추가하여 AI API 호출 로직을 통합
- `safety.py` 모듈 추가로 민감정보 마스킹 구현
- CLI에 `--model`, `--temperature`, `--max-tokens`, `--safe-mode` 옵션 추가

## How to Test
- `python main.py commit --safe-mode` 실행 시 민감정보가 가려지는지 확인
- `python main.py pr --model claude-haiku-4 --temperature 0.5` 실행 시 옵션이 적용되는지 확인
---------------
```

## 출력 검증 규칙

- 커밋 제목: 50자 초과 시 경고, 72자 초과 시 줄임
- PR 제목: 80자 초과 시 줄임
- PR 본문: Why / What / How to Test 섹션과 불릿이 없으면 자동 추가

## 주의사항

- **민감정보**: diff는 외부 AI 서버로 전송됩니다. `--safe-mode`는 API 키, 이메일, 전화번호, 비밀번호 형태를 가리고 최대 10개 파일, 200줄까지만 보냅니다. 모든 민감정보를 찾아내지는 못하므로 비밀 값은 코드에 적지 마세요.
- **비용**: 명령 1회당 AI API를 1회 호출합니다. 작은 단위로 나눠 필요할 때만 실행하는 것을 권장합니다.
- **검토**: 결과는 초안입니다. 사실과 다른 내용이 있을 수 있으니 확인한 뒤 사용하세요.