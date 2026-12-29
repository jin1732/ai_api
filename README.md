# AI 기반 Git 커밋/PR 자동 생성기 (AI API Mission)

#### 이 프로젝트는 Anthropic Claude API를 활용하여 git diff 결과를 입력으로 받아 커밋 메시지와 Pull Request 초안을 자동 생성하는 Python CLI 도구입니다. 단순 API 호출을 넘어, 프롬프트 설계를 통해 AI 결과물의 품질을 직접 제어하고 Git 자동화 흐름을 하나로 연결하는 경험을 제공합니다.
---

<br><br>

>## 1. 실행 환경

- Language: Python 3.12.13
- OS: macOS Sonoma
- Shell: zsh
- IDE: Visual Studio Code 1.112.0
- Git: 2.53.0
- Package Manager: pip 26.0
- AI Provider: Anthropic
- AI SDK: Anthropic Python SDK 2.20.0
- AI Model: Claude Sonnet 4 (기본값, CLI 옵션으로 변경 가능)
- Execution: CLI (Command Line Interface)
- API Authentication: Anthropic API Key (환경변수 관리)

<br><br>

>## 2. 사전 준비: 개발 환경 구성 

#### ① 교육기관 API 사용 환경 준비
- 교육기관에서 제공하는 Claude API 사용 환경에 접속합니다.
- API 사용 권한 및 발급받은 API Key를 확인합니다.
- API Key는 외부에 노출되지 않도록 관리합니다.

#### ② Python 가상환경(.venv) 구성
- .venv는 프로젝트에 필요한 Python 패키지를 독립적으로 설치하고 관리하는 가상환경입니다.
- 현재 터미널이 사용할 Python 환경을 .venv로 전환

```zsh
son1732321732@c4r2s8 ai_api % python3.12 -m venv .venv # 가상환경을 만든다.
son1732321732@c4r2s8 ai_api % source .venv/bin/activate # 가상환경을 활성화한다.
(.venv) son1732321732@c4r2s8 ai_api % deactivate # 가상환경을 종료한다.
```

#### ③ requirements.txt 작성
- 이 프로젝트에 필요한 Python 패키지 목록을 기록하는 파일
```zsh
(.venv) son1732321732@c4r2s8 ai_api % cat requirements.txt
anthropic==2.20.0
python-dotenv%        
```
- anthropic==2.20.0 : Claude API를 Python에서 호출하기 위한 라이브러리
- python-dotenv : .env 파일의 환경변수를 Python으로 불러오는 라이브러리

#### ④ Anthropic Python SDK 설치
- requirements.txt에 적힌 라이브러리들을 pip로 설치
```zsh
((.venv) ) son1732321732@c4r2s8 ai_api % pip install -r requirements.txt
```

- pip으로 anthropic과 python-dotenv 두 개의 라이브러리가 제대로 설치되었는지 확인
```zsh
((.venv) ) son1732321732@c4r2s8 ai_api % pip show anthropic python-dotenv
Name: anthropic
Version: 2.20.0
Summary: The official Python library for the anthropic API
Home-page: https://github.com/anthropics/anthropic-sdk-python
Author: 
Author-email: Anthropic <support@anthropic.com>
License: Apache-2.0
Location: /Users/son1732321732/Documents/ai_api/.venv/lib/python3.12/site-packages
Requires: anyio, docstring-parser, httpx2, jiter, opentelemetry-api, pydantic, sniffio, typing-extensions
Required-by: 
---
Name: python-dotenv
Version: 1.2.4
Summary: Read key-value pairs from a .env file and set them as environment variables
Home-page: 
Author: 
Author-email: Saurabh Kumar <me+github@saurabh-kumar.com>
License: BSD-3-Clause
Location: /Users/son1732321732/Documents/ai_api/.venv/lib/python3.12/site-packages
Requires: 
Required-by: 
```

#### ⑤ .env 파일 생성 및 API Key 환경변수 설정
-**.env 환경변수 파일**: API Key와 API 접속 주소처럼 외부에 노출하면 안 되는 설정 정보를 보관합니다.<dr>
  - ANTHROPIC_API_KEY=발급받은_API_KEY<dr>
  - ANTHROPIC_BASE_URL=https://copa.codyssey.kr

#### ⑥ .gitignore 설정
- gitignore 파일에 Git 저장소에 올리지 않을 파일과 폴더를 등록합니다.
```zsh
# Virtual environment
.venv/
venv/
env/

# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd
.Python
*.egg-info/
dist/
build/

# Environment variables
.env
.env.local
*.env

# IDE
.vscode/settings.json
.idea/

# OS
.DS_Store
Thumbs.db

# Test / coverage
.coverage
htmlcov/
.pytest_cache/
```

#### ⑦ API 환경변수 설정 확인
- .env 파일에 API Key가 정상적으로 설정되었는지 확인합니다.
```zsh
((.venv) ) son1732321732@c4r2s8 ai_api % python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', '설정됨' if os.getenv('ANTHROPIC_API_KEY') else '설정되지 않음'); print('Base URL:', os.getenv('ANTHROPIC_BASE_URL', '설정되지 않음'))"
API Key: 설정됨
Base URL: https://copa.codyssey.kr
```

#### ⑧ Claude API 연결 테스트
- test_api.py를 실행하여 교육기관 API에 실제 요청을 보내고 응답을 확인합니다.

```zsh
((.venv) ) son1732321732@c4r2s8 ai_api % python3 test_api.py
API 호출 성공!
Claude 응답:
안녕하세요! 👋

교육기관 Claude API 연결 테스트를 도와드리겠습니다.

현재 정상적으로 연결되어 있으며, 질문에 응답 가능한 상태입니다.

추가로 필요하신 테스트나 질문이 있으신가요?
```
![Claude API 연결 테스트](images/claude-api-success.png)

![Claude API 연결 구조](images/test_api.png)

<br><br>

>## 3. 프로젝트 구조 확인

```zsh
ai_api/
├── .env                    # API Key 및 API 접속 주소 저장 (Git 제외)
├── .env.example            # 환경변수 설정 예시
├── .gitignore              # Git 제외 파일 및 폴더 설정
├── .venv/                  # Python 가상환경 (Git 제외)
├── git_utils.py            # Git 변경 사항 수집
├── security.py             # 보안 기능 구현 (신규)
├── ai_client.py            # Claude API 연결 및 응답 처리
├── main.py                 # 프로그램 실행 및 전체 기능 제어
├── prompt.py               # AI에게 전달할 프롬프트 작성 및 관리
├── validator.py            # AI 생성 커밋 메시지와 PR 설명 검증
├── test_api.py             # Claude API 연결 테스트
├── requirements.txt        # Python 패키지 목록
└── README.md               # 프로젝트 소개 및 설치·실행 방법 안내
└── test_git_integration.py # Git 변경 내용 수집 기능 테스트
└── test_api.py             # AI API 호출 및 응답 생성 테스트
└── test_parameters.py.     # max_tokens 및 프롬프트 설정에 따른 응답 비교 테스트
└── test_ai_validation.py   # AI 생성 PR 제목 및 설명 검증 테스트
└── test_prompt.py          # Commit 및 PR 프롬프트 생성 테스트
└── test_security.py        # 민감정보 마스킹 및 Diff 크기 제한 테스트
```

<br><br>

>## 4. CLI 사용 방법

#### 프로그램 실행
프로젝트 루트 디렉토리에서 다음 명령어를 실행합니다.

```zsh
# 기본 실행 (Commit 메시지 + PR 설명 모두 생성)
python main.py

# 도움말 보기
python main.py --help
```

#### CLI 옵션

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| `command` | 생성할 항목: `commit`(커밋만), `pr`(PR만), `all`(모두) | `all` |
| `-model` | 사용할 AI 모델 | `claude-sonnet-4` |
| `-temperature` | 모델의 창의성 수준 (0.0~1.0) | `0.2` |
| `-max-tokens` | 최대 생성 토큰 수 | `2000` |

#### 사용 예시

```zsh
# 1. Commit 메시지만 생성
python main.py commit

# 2. PR 설명만 생성
python main.py pr

# 3. 모두 생성 (기본값)
python main.py all

# 4. 커스텀 모델로 실행
python main.py -model claude-opus -temperature 0.3

# 5. 많은 토큰으로 더 상세한 설명 생성
python main.py all -max-tokens 3000

# 6. 창의성을 높여서 실행
python main.py commit -temperature 0.7

# 7. 모든 옵션 커스터마이징
python main.py all -model claude-opus -temperature 0.5 -max-tokens 2500
```

#### 실행 흐름

```
1단계: Git 변경 내용 수집
  ├─ git status 실행
  ├─ git diff 실행
  └─ 미추적 파일 확인

2단계: 보안 처리
  ├─ 민감정보 마스킹 (API Key, 비밀번호 등)
  └─ Diff 크기 제한 (최대 길이 제한)

3단계: 사용자 승인
  └─ "AI API로 전송하시겠습니까?" 프롬프트

4단계: AI 생성 (command 옵션에 따라)
  ├─ Commit 메시지 생성
  └─ PR 설명 생성 (Why/What/How to Test 포함)

5단계: 검증 및 출력
  ├─ 형식 검증 (길이, 필수 항목)
  └─ 최종 결과 출력

6단계: API 호출 통계 출력
  └─ 총 API 호출 횟수 표시
```

#### 출력 예시

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📌 생성된 Commit 메시지
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
feat: AI API 연동 기능 추가

- ai_client.py에 API 호출 함수 구현
- 환경변수로 API Key 관리
- 에러 처리 추가
──────────────────────────────────────────────────────────────

📊 API 호출 통계:
  - 총 API 호출 횟수: 2회
  - 호출 상태: ✓ 완료
```

<br><br>

>## 5. Git Integration

##### Git 저장소에서 커밋되지 않은 변경 사항을 수집하여 AI가 Commit 메시지와 Pull Request 설명을 생성할 수 있도록 데이터를 준비합니다.

#### ① 구현 파일: git_utils.py
- **git_utils.py** : Git 변경 상태 및 파일 내용 수집
- subprocess를 이용한 Git 명령어 실행
- git status --short를 이용한 변경 파일 상태 확인
- git diff HEAD를 이용한 추적 파일의 변경 내용 수집
- git ls-files --others --exclude-standard를 이용한 미추적 파일 검색
- 미추적 파일의 이름과 내용 수집
- 수집한 변경 정보를 하나의 딕셔너리로 통합

```python
import subprocess
import os


def run_git_command(command):
    """Git 명령어를 실행하고 결과를 반환한다."""
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())

    return result.stdout.strip()


def get_git_status():
    """Git 저장소의 변경 상태를 가져온다."""
    return run_git_command(["git", "status", "--short"])


def get_git_diff():
    """커밋되지 않은 변경 내용을 가져온다."""
    return run_git_command(["git", "diff", "HEAD"])

def get_untracked_files():
    """Git이 아직 추적하지 않는 신규 파일의 내용을 가져온다."""
    files = run_git_command(["git", "ls-files", "--others", "--exclude-standard"])

    untracked_changes = []

    if not files:
        return untracked_changes

    for file_path in files.splitlines():
        if os.path.isfile(file_path):
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            untracked_changes.append({
                "file": file_path,
                "content": content
            })

    return untracked_changes

def get_git_changes():
    """변경 파일과 내용을 하나로 수집한다."""
    status = get_git_status()
    diff = get_git_diff()
    untracked = get_untracked_files()

    if not status and not diff and not untracked:
        return None

    return {
        "status": status,
        "diff": diff,
        "untracked": untracked
    }
```

#### ② 테스트 결과

**테스트 파일 생성 및 실행**
```zsh
(.venv) son1732321732@c4r2s8 ai_api % cat > test_git_integration.py << 'EOF'
# ... (test_git_integration.py 생성)
EOF

(.venv) son1732321732@c4r2s8 ai_api % python3 test_git_integration.py
```

**테스트 실행 결과**

```zsh
((.venv) ) son1732321732@c4r2s8 ai_api % python3 test_git_integration.py
======================================================================
Git Integration 테스트
======================================================================

1️⃣  get_git_status() 테스트
----------------------------------------------------------------------
✓ 성공
결과:
M README.md
?? git_integration_demo.sh
?? test_git_integration.py

2️⃣  get_git_diff() 테스트
----------------------------------------------------------------------
✓ 성공
결과 (처음 500자):
diff --git a/README.md b/README.md
index 0669654..eb6c2be 100644
--- a/README.md
+++ b/README.md
@@ -167,4 +167,209 @@ ai_api/
 └── README.md             # 프로젝트 소개 및 설치·실행 방법 안내

3️⃣  get_untracked_files() 테스트
----------------------------------------------------------------------
✓ 성공
미추적 파일 수: 2개
  - git_integration_demo.sh
    내용: #!/bin/zsh\n\necho ""\necho "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"\necho "...
  - test_git_integration.py
    내용: """\nGit Integration 테스트 파일\ngit_utils.py의 모든 함수를 테스트하고 결과를 출력한다.\n"""\n\nfrom git_utils import (\n    run...

4️⃣  get_git_changes() 테스트
----------------------------------------------------------------------
✓ 성공
통합 결과:
  - status: 65 bytes
  - diff: 5193 bytes
  - untracked: 2개 파일

======================================================================
테스트 완료!
======================================================================
```

#### ③ Git 명령어 실행을 통한 변경 사항 확인

**명령어 1: git status --short**
```zsh
(.venv) son1732321732@c4r2s8 ai_api % git status --short
 M README.md
?? test_git_integration.py
```

**명령어 2: git diff HEAD**
```zsh
(.venv) son1732321732@c4r2s8 ai_api % git diff HEAD
diff --git a/README.md b/README.md
index 0669654..923d680 100644
--- a/README.md
+++ b/README.md
@@ -167,4 +167,7 @@ ai_api/
 └── README.md             # 프로젝트 소개 및 설치·실행 방법 안내
 ```
 
**명령어 3: git ls-files --others --exclude-standard**

```zsh
(.venv) son1732321732@c4r2s8 ai_api % git ls-files --others --exclude-standard
test_git_integration.py
```

#### 테스트 검증 결과

| 항목 | 결과 |
|------|------|
| 파일 이름 수집 | ✓ 성공 |
| 파일 내용 수집 | ✓ 성공 |
| Git 변경 상태 수집 | ✓ 성공 |
| 추적 파일 변경 내용 수집 | ✓ 성공 |
| 미추적 파일 수집 | ✓ 성공 |
| 전체 변경 정보 통합 | ✓ 성공 |

<br><br>

## 6. Security - 민감정보 보호

##### Git 변경 내용을 AI API로 전달하기 전에 민감정보를 보호하고, 전송량을 제한하며, 사용자의 전송 승인을 받는 보안 기능을 구현합니다.

#### ① 구현 파일: security.py
- security.py : 보안 기능 구현
- Safe Mode를 이용한 AI API 전송 전 사용자 확인
- API Key, Password, Token 등 민감정보 마스킹
- Git Diff 전송 문자 수 제한
- 보안 처리를 위한 함수별 기능 분리

#### ② Safe Mode
- confirm_safe_mode() : AI API로 변경 내용을 전송하기 전에 사용자 확인
- y 입력 시 True 반환
- n 입력 시 False 반환
- .strip().lower()를 이용하여 입력값의 공백 및 대소문자 처리

**Safe Mode 테스트**
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c 'from security import confirm_safe_mode; print("승인 결과:", confirm_safe_mode())'
변경 내용을 AI API로 전송하시겠습니까? (y/n): y
승인 결과: True
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c 'from security import confirm_safe_mode; print("승인 결과:", confirm_safe_mode())'
변경 내용을 AI API로 전송하시겠습니까? (y/n): n
승인 결과: False
```

#### ③ 민감정보 마스킹
- mask_sensitive_data(text) : 텍스트에 포함된 민감정보 보호
- 정규표현식(re)을 이용한 민감정보 패턴 검색
- API_KEY, password, token 값 마스킹
- 마스킹 결과를 [MASKED]로 표시

**민감정보 마스킹 테스트**
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c 'from security import mask_sensitive_data; text = "api_key=abc123 password=pass123 token=xyz789"; print(mask_sensitive_data(text))'
api_key=[MASKED] password=[MASKED] token=[MASKED]
```

#### ④ Diff 전송량 제한
- limit_diff_size(diff, max_chars=10000) : Git Diff 최대 문자 수 제한
- 기본 최대 길이 10,000자 설정
- 제한된 길이를 초과하면 앞부분만 유지
- 생략된 내용에 안내 문구 추가

**Diff 전송량 제한 테스트**
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c 'from security import limit_diff_size; diff = "A" * 20; result = limit_diff_size(diff, max_chars=10); print(result); print("결과 길이:", len(result))'
AAAAAAAAAA

[Diff 내용이 길어 일부 생략되었습니다.]
```

#### ⑤ 구현 결과
- Safe Mode 허용 및 거부 테스트 성공
- API Key, Password, Token 마스킹 테스트 성공
- Diff 최대 문자 수 제한 테스트 성공
- 세 가지 보안 함수의 독립 및 통합 실행 확인

**보안 기능 통합 테스트**
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from security import confirm_safe_mode, mask_sensitive_data, limit_diff_size; print('1. Safe Mode:', confirm_safe_mode()); print('2. Masking:', mask_sensitive_data('API_KEY=secret123 password=abc123 token=xyz789')); print('3. Diff Limit:', limit_diff_size('A' * 20, max_chars=10))"
변경 내용을 AI API로 전송하시겠습니까? (y/n): y
1. Safe Mode: True
2. Masking: API_KEY=[MASKED] password=[MASKED] token=[MASKED]
3. Diff Limit: AAAAAAAAAA

[Diff 내용이 길어 일부 생략되었습니다.]
```

<br><br>

## 7. AI API Integration

##### Anthropic Claude API를 연결하고 Git 변경 내용 등을 프롬프트로 전달하여 AI 응답을 생성하는 기능을 구현합니다.

#### ① 구현 파일: ai_client.py
- **ai_client.py** : AI API 연결 및 응답 처리
- python-dotenv를 이용한 환경변수 불러오기
- 교육기관 API Key 및 Base URL을 이용한 클라이언트 생성
- Claude Sonnet 4 모델을 이용한 텍스트 생성
- API 오류 유형별 예외 처리
- API 호출 시도 횟수 관리

#### ② API 클라이언트 생성
- create_client() : Anthropic 클라이언트 생성
- .env 파일에서 API Key와 Base URL 불러오기
- API Key 또는 Base URL이 설정되지 않은 경우 ValueError 발생

```zsh
def create_client():
    """교육기관 API에 연결할 Anthropic 클라이언트를 생성한다."""

    api_key = os.getenv("ANTHROPIC_API_KEY")
    base_url = os.getenv("ANTHROPIC_BASE_URL")

    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY가 설정되지 않았습니다.")

    if not base_url:
        raise ValueError("ANTHROPIC_BASE_URL이 설정되지 않았습니다.")

    return Anthropic(
        api_key=api_key,
        base_url=base_url
    )
```

#### ③ AI 텍스트 생성 함수
- generate_text(prompt, model, max_tokens) : 프롬프트를 API에 전달하고 생성된 텍스트를 반환
- model : 사용할 AI 모델 (기본값: claude-sonnet-4)
- max_tokens : 최대 응답 토큰 수 (기본값: 1024)
- temperature : AI 응답의 다양성 조절 (기본값: 0.2)
- prompt : AI에게 전달할 입력 내용
- API 응답에서 텍스트 블록만 추출하여 반환

#### ④ API 호출 횟수 관리
- API_CALL_COUNT : API 호출 시도 횟수를 저장하는 전역 변수
- global API_CALL_COUNT : 함수 내부에서 전역 변수 수정
- API 요청 직전에 호출 횟수를 1 증가
- API 요청 성공 여부와 관계없이 시도 횟수 기록

**API 요청 설정**
- temperature 값은 extra_body를 이용하여 전달
- anthropic-version 헤더를 2023-06-01로 지정

**API 호출 횟수 테스트 결과**
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "import ai_client; result = ai_client.generate_text('안녕하세요. API 연결 테스트입니다.'); print('Claude 응답:', result); print('API 호출 시도 횟수:', ai_client.API_CALL_COUNT)"
Claude 응답: 안녕하세요! 👋

API 연결 테스트가 **정상적으로 작동**하고 있습니다! ✅

연결이 성공적으로 이루어진 것 같네요. 무엇을 도와드릴까요? 😊
API 호출 시도 횟수: 1
```

#### ⑤ API 오류 처리
- API 요청 중 발생할 수 있는 오류를 유형별로 구분하고 사용자에게 이해하기 쉬운 메시지를 전달합니다.

```python
def generate_text(
    prompt,
    model="claude-sonnet-4",
    max_tokens=1024,
    temperature=0.2
):
    ...
    try:
        ...
    except AuthenticationError:
        raise RuntimeError("API 인증에 실패했습니다. API Key를 확인하세요.")

    except RateLimitError:
        raise RuntimeError("API 호출 한도를 초과했습니다. 잠시 후 다시 시도하세요.")

    except APITimeoutError:
        raise RuntimeError("API 응답 시간이 초과되었습니다.")

    except APIConnectionError:
        raise RuntimeError("API 서버에 연결할 수 없습니다. 인터넷 연결을 확인하세요.")

    except APIStatusError as e:
        raise RuntimeError(f"API 서버 오류가 발생했습니다. 상태 코드: {e.status_code}")
```

| 오류 유형 | 처리 내용 |
|---|---|
| AuthenticationError | API 인증 실패 |
| RateLimitError | API 호출 한도 초과 |
| APITimeoutError | API 응답 시간 초과 |
| APIConnectionError | API 서버 연결 실패 |
| APIStatusError | 기타 API 서버 오류 및 상태 코드 출력 |

**오류 처리 테스트 결과**
- 인증 오류 테스트 (AuthenticationError)
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from unittest.mock import patch; from anthropic import AuthenticationError; import ai_client; fake_response = type('Response', (), {'status_code': 401, 'headers': {}, 'request': None})(); error = AuthenticationError('인증 실패 테스트', response=fake_response, body=None); patcher = patch('ai_client.create_client'); mock_client = patcher.start(); mock_client.return_value.messages.create.side_effect = error; exec(\"try:\\n ai_client.generate_text('테스트')\\nexcept RuntimeError as e:\\n print(e)\"); patcher.stop()"
API 인증에 실패했습니다. API Key를 확인하세요.
```

- API 호출 한도 초과 테스트(RateLimitError)
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from unittest.mock import patch; from anthropic import RateLimitError; import ai_client; fake_response = type('Response', (), {'status_code': 429, 'headers': {}, 'request': None})(); error = RateLimitError('호출 한도 초과 테스트', response=fake_response, body=None); patcher = patch('ai_client.create_client'); mock_client = patcher.start(); mock_client.return_value.messages.create.side_effect = error; exec(\"try:\\n ai_client.generate_text('테스트')\\nexcept RuntimeError as e:\\n print(e)\"); patcher.stop()"
API 호출 한도를 초과했습니다. 잠시 후 다시 시도하세요.
```

- 응답 시간 초과 테스트(APITimeoutError)
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from unittest.mock import patch; from anthropic import APITimeoutError; import ai_client; error = APITimeoutError(request=None); patcher = patch('ai_client.create_client'); mock_client = patcher.start(); mock_client.return_value.messages.create.side_effect = error; exec(\"try:\\n ai_client.generate_text('테스트')\\nexcept RuntimeError as e:\\n print(e)\"); patcher.stop()"
API 응답 시간이 초과되었습니다.
```

- 서버 연결 실패 테스트(APIConnectionError)
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from unittest.mock import patch; from anthropic import APIConnectionError; import ai_client; error = APIConnectionError(request=None); patcher = patch('ai_client.create_client'); mock_client = patcher.start(); mock_client.return_value.messages.create.side_effect = error; exec(\"try:\\n ai_client.generate_text('테스트')\\nexcept RuntimeError as e:\\n print(e)\"); patcher.stop()"
API 서버에 연결할 수 없습니다. 인터넷 연결을 확인하세요.
```

- 기타 API 서버 오류 테스트(APIStatusError)
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from unittest.mock import patch; from anthropic import APIStatusError; import ai_client; fake_response = type('Response', (), {'status_code': 500, 'headers': {}, 'request': None})(); error = APIStatusError('서버 오류 테스트', response=fake_response, body=None); patcher = patch('ai_client.create_client'); mock_client = patcher.start(); mock_client.return_value.messages.create.side_effect = error; exec(\"try:\\n ai_client.generate_text('테스트')\\nexcept RuntimeError as e:\\n print(e)\"); patcher.stop()"
API 서버 오류가 발생했습니다. 상태 코드: 500
```

#### ⑥ Temperature 설정 및 파라미터 테스트
- 기존에는 Temperature 인자를 직접 전달했을 때 API 오류가 발생하여 적용하지 않았습니다.
- 이후 API 요청 방식을 조정하여 extra_body를 통해 Temperature 값을 전달하도록 변경했습니다.

```python

def generate_text(
    prompt,
    model="claude-sonnet-4",
    max_tokens=1024,
    temperature=0.2
):
    """AI API에 프롬프트를 전송하고 응답을 생성한다."""
    global API_CALL_COUNT
    client = create_client()

    try:
        API_CALL_COUNT += 1

        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            extra_body={
                "temperature": temperature
            },
            extra_headers={
                "anthropic-version": "2023-06-01"
            }
        )
```
<dr>

**Temperature 설정 및 변경 테스트**
- 두 설정에서 API 응답 생성 성공
- 응답 문구와 표현 방식에 차이가 나타남
- 단, 두 번의 실행만으로 Temperature에 따른 일관된 변화까지 검증한 것은 아님

| 항목 | 실험 A | 실험 B |
|---|---|---|
| Temperature | 0.1 | 0.8 |
| max_tokens | 100 | 100 |
| API 호출 | 성공 | 성공 |

- Temperature:0.1
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 test_api.py
API 호출 성공!
Claude 응답:
안녕하세요! 👋

교육기관 Claude API 연결 테스트가 정상 작동하는 것으로 보입니다.

무엇을 도와드릴까요?
```
<dr>

- Temperature:0.8
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 test_api.py
API 호출 성공!
Claude 응답:
안녕하세요! 👋

교육기관 Claude API 연결 테스트를 확인했습니다.

정상 작동 중입니다. 어떤 도움이 필요하신가요?
```
<dr>

**max_tokens 설정 및 변경 테스트**
- 동일한 프롬프트와 Temperature 설정을 유지하고 max_tokens 값만 변경하여 테스트했습니다.
- max_tokens=100에서는 응답이 Why 항목 일부에서 종료됨
- max_tokens=500에서는 Why 항목이 상세해지고 What 항목까지 출력됨
- max_tokens 값을 높이면 AI가 더 많은 토큰을 출력할 수 있습니다.
- max_tokens는 최대 출력 토큰 수를 제한하며, 설정한 토큰 수만큼 반드시 출력하는 것은 아님

| 항목 | 실험 A | 실험 B |
|---|---|---|
| Temperature | 0.2 | 0.2 |
| max_tokens | 100 | 500 |
| API 호출 | 성공 | 성공 |
| 응답 길이 | 짧음 | 더 김 |
| 응답 내용 | Why 항목 일부 | Why 상세 및 What 항목 시작 |

- max_tokens:100
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 test_api.py
API 호출 성공!
Claude 응답:
# Pull Request: 사용자 로그인 기능 구현

## 1. Why (필요한 이유)

- **사용자 인증 체계 구축**: 애플리케이션에 접근하는 사용자를 식별하고 관리하기 위한 기본적인 인증 시스템이 필요합니다. 
((.venv) ) son1732321732@c4r3s8 ai_api %
```
<dr>

- max_tokens:500
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 test_api.py
API 호출 성공!
Claude 응답:
# Pull Request: 사용자 로그인 기능 구현

## 1. Why (필요한 이유)

- **보안 강화**: 사용자 인증 시스템을 통해 애플리케이션에 접근하는 사용자를 검증하고, 무단 접근을 방지할 수 있습니다.
- **사용자 경험 개선**: 개인화된 서비스 제공을 위해 사용자를 식별할 수 있는 기능이 필수적입니다. 로그인을 통해 각 사용자의 데이터를 안전하게 관리할 수 있습니다.
- **데이터 보호**: 로그인 정보 유효성 검사를 통해 잘못된 형식의 데이터 입력을 사전에 차단하고, 데이터베이스 오류를 예방합니다.
- **사용자 편의성**: 로그인 실패 시 명확한 오류 메시지를 제공하여 사용자가 문제를 쉽게 파악하고 해결할 수 있도록 돕습니다.

---

## 2. What (추가된 기능)

### 2-1. 사용자 로그인 기능
- 사용자가 이메일(또는 아이디)과 비밀번호를 입력하여 로그인할 수 있습니다.
- 로그인 성공 시 사용자 세션이 생성되고, 인증 토큰이 발급됩니다.
- 로그인한 사용자는 보호된 페이지와 기능에 접근할 수 있습니다.

### 2-2
```

#### ⑦ 구현 및 테스트 결과
- 교육기관 Claude API 연결 및 응답 성공
- 모델 및 최대 응답 토큰 설정 확인
- Temperature 설정 전달 및 변경 테스트 성공
- max_tokens 변경에 따른 응답 길이 차이 확인
- API 호출 시도 횟수 증가 테스트 성공
- 5가지 API 오류 처리 테스트 성공
- 실제 API 호출과 가짜 오류를 이용한 테스트 구분

<br><br>

## 8. Commit 메시지 생성 기능

##### Git 변경 내용을 바탕으로 AI가 적절한 Commit 메시지를 생성할 수 있도록 프롬프트를 구성하는 기능을 구현합니다.

#### ① 구현 파일: prompt.py
- prompt.py : Commit 메시지 생성을 위한 프롬프트 작성
- create_commit_prompt(diff) : Git 변경 내용을 입력받아 프롬프트 생성
- Conventional Commits 형식에 따른 제목 작성 규칙 지정
- Commit 제목과 본문 출력 형식 지정
- 생성된 프롬프트를 ai_client.py의 generate_text() 함수에 전달하여 AI 응답 생성

#### ② Commit 프롬프트 생성 함수
- create_commit_prompt(diff) : Git 변경 내용을 바탕으로 Commit 메시지 생성을 요청하는 프롬프트를 반환
- diff : Commit 메시지 생성을 위해 AI에게 전달할 Git 변경 내용
- return f"""...""" : 여러 줄의 프롬프트 문자열 반환
- {diff} : 실제 Git 변경 내용이 삽입되는 위치

```python
def create_commit_prompt(diff):
    """Git 변경 내용을 바탕으로 Commit 메시지 생성을 요청하는 프롬프트를 만든다."""

    return f"""
다음 Git 변경 내용을 분석하여 적절한 Commit 메시지를 작성해주세요.

[작성 규칙]
1. 제목은 한 줄로 작성해주세요.
2. 제목은 50자 이내를 권장하며, 최대 72자를 넘지 않도록 해주세요.
3. Conventional Commits 형식을 사용해주세요.
   예: feat:, fix:, docs:, refactor:, test:
4. 변경 사항을 명확하고 간결하게 표현해주세요.
5. 본문은 필요한 경우에만 작성해주세요.
6. 불필요한 설명이나 인사말은 작성하지 마세요.

[Git 변경 내용]
{diff}

[출력 형식]
Commit 제목

필요한 경우 변경 사항을 설명하는 본문
"""
```
<dr>

#### ③ 프롬프트 생성 테스트 결과

- 함수 실행 테스트
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from prompt import create_commit_prompt; print(create_commit_prompt('feat: 사용자 로그인 기능 추가'))"

다음 Git 변경 내용을 분석하여 적절한 Commit 메시지를 작성해주세요.

[작성 규칙]
1. 제목은 한 줄로 작성해주세요.
2. 제목은 50자 이내를 권장하며, 최대 72자를 넘지 않도록 해주세요.
3. Conventional Commits 형식을 사용해주세요.
   예: feat:, fix:, docs:, refactor:, test:
4. 변경 사항을 명확하고 간결하게 표현해주세요.
5. 본문은 필요한 경우에만 작성해주세요.
6. 불필요한 설명이나 인사말은 작성하지 마세요.

[Git 변경 내용]
feat: 사용자 로그인 기능 추가

[출력 형식]
Commit 제목

필요한 경우 변경 사항을 설명하는 본문
```
<dr>

- 실제 AI Commit 메시지 생성 테스트

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from prompt import create_commit_prompt; from ai_client import generate_text; diff='사용자 로그인 기능 추가\n로그인 정보 유효성 검사 추가\n로그인 실패 오류 메시지 추가'; prompt=create_commit_prompt(diff); print('AI Commit 메시지 생성 결과:'); print(generate_text(prompt=prompt, model='claude-sonnet-4', max_tokens=300, temperature=0.2))"
AI Commit 메시지 생성 결과:
feat: 사용자 로그인 기능 추가

- 로그인 정보 유효성 검사 구현
- 로그인 실패 오류 메시지 추가
```
<dr>

- Git 변경 내용이 없을 때의 동작 확인

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from prompt import create_commit_prompt; print(create_commit_prompt(''))"

다음 Git 변경 내용을 분석하여 적절한 Commit 메시지를 작성해주세요.

[작성 규칙]
1. 제목은 한 줄로 작성해주세요.
2. 제목은 50자 이내를 권장하며, 최대 72자를 넘지 않도록 해주세요.
3. Conventional Commits 형식을 사용해주세요.
   예: feat:, fix:, docs:, refactor:, test:
4. 변경 사항을 명확하고 간결하게 표현해주세요.
5. 본문은 필요한 경우에만 작성해주세요.
6. 불필요한 설명이나 인사말은 작성하지 마세요.

[Git 변경 내용]


[출력 형식]
Commit 제목

필요한 경우 변경 사항을 설명하는 본문
```

- API 오류 상황 확인

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from ai_client import generate_text; from prompt import create_commit_prompt
try:
    print(generate_text(create_commit_prompt('로그인 기능 추가'), model='잘못된모델명', max_tokens=100, temperature=0.2))
except RuntimeError as e:
    print('API 오류 처리 결과:')
    print(e)"
API 오류 처리 결과:
API 서버 오류가 발생했습니다. 상태 코드: 404, 상세 내용: {"type":"error","error":{"type":"not_found_error","message":"Model not found.","request_id":"pub-144b02de3c7849848935f2d6fa019e7f"},"request_id":"pub-144b02de3c7849848935f2d6fa019e7f"}
```

#### ④ 프롬프트 생성 테스트 결과
- prompt.py Commit 프롬프트 생성 함수 구현
- 파이썬 문법 검사 성공
- 프롬프트 생성 및 Git 변경 내용 삽입 테스트 성공
- Claude API를 이용한 실제 Commit 메시지 생성 성공
- Conventional Commits 형식에 따른 제목 생성 확인
- Git 변경 내용을 반영한 Commit 본문 생성 확인
- 빈 Git 변경 내용 입력 시 함수 실행 확인
- 잘못된 모델명 입력에 따른 API 오류 처리 확인

**현재 구현 범위 및 한계**
- Commit 메시지 생성을 위한 프롬프트 작성 및 AI 응답 생성까지 구현
- 빈 변경 내용 사전 차단 기능은 미구현
- 생성된 Commit 제목의 실제 글자 수 검증 기능은 미구현
- Git 변경 내용 자동 수집 및 CLI 연결은 후속 단계에서 구현 예정

<br><br>

## 9. Pull Request 설명 생성 기능

##### Git 변경 내용을 바탕으로 AI가 Pull Request 제목과 설명을 생성할 수 있도록 프롬프트를 구성하는 기능을 구현합니다.

#### ① 구현 파일: prompt.py
- prompt.py : Pull Request 설명 생성을 위한 프롬프트 작성
- create_pr_prompt(diff) : Git 변경 내용을 입력받아 PR 작성 프롬프트 생성
- PR 제목 및 본문 작성 규칙 지정
- Why, What, How to Test 세 가지 필수 항목 지정
- 각 항목에 3개 이상의 bullet point 작성 요청
- 기존 ai_client.py의 generate_text() 함수를 이용하여 AI 응답 생성
<dr>

#### ② PR 프롬프트 생성 함수
- create_pr_prompt(diff) : Git 변경 내용을 바탕으로 PR 설명 생성을 요청하는 프롬프트를 반환
- diff : PR 설명 생성을 위해 AI에게 전달할 Git 변경 내용
- return f"""...""" : 여러 줄의 프롬프트 문자열 반환
- {diff} : 실제 Git 변경 내용이 삽입되는 위치

```python
def create_pr_prompt(diff):
    """Git 변경 내용을 바탕으로 Pull Request 설명 생성을 요청하는 프롬프트를 만든다."""

    return f"""
다음 Git 변경 내용을 분석하여 Pull Request 설명을 작성해주세요.

[작성 규칙]
1. PR 제목을 명확하고 간결하게 작성해주세요.
2. PR 제목은 최대 80자를 넘지 않도록 해주세요.
3. 다음 세 가지 항목을 반드시 포함해주세요.
   - Why: 이 기능이나 변경이 필요한 이유
   - What: 실제로 변경하거나 추가한 내용
   - How to Test: 변경 사항을 확인하는 테스트 방법
4. 각 항목에는 3개 이상의 bullet point를 작성해주세요.
5. Git 변경 내용에 없는 사실을 임의로 만들어내지 마세요.
6. 초보 개발자도 이해할 수 있도록 작성해주세요.

[Git 변경 내용]
{diff}

[출력 형식]
PR 제목

## Why
- 

## What
- 

## How to Test
- 
"""
```

#### ③ PR 프롬프트 생성 테스트 결과

- PR 프롬프트 함수 실행 테스트

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from prompt import create_pr_prompt; print(create_pr_prompt('사용자 로그인 기능 추가\n로그인 정보 유효성 검사 추가\n로그인 실패 오류 메시지 추가'))"

다음 Git 변경 내용을 분석하여 Pull Request 설명을 작성해주세요.

[작성 규칙]
1. PR 제목을 명확하고 간결하게 작성해주세요.
2. PR 제목은 최대 80자를 넘지 않도록 해주세요.
3. 다음 세 가지 항목을 반드시 포함해주세요.
   - Why: 이 기능이나 변경이 필요한 이유
   - What: 실제로 변경하거나 추가한 내용
   - How to Test: 변경 사항을 확인하는 테스트 방법
4. 각 항목에는 3개 이상의 bullet point를 작성해주세요.
5. Git 변경 내용에 없는 사실을 임의로 만들어내지 마세요.
6. 초보 개발자도 이해할 수 있도록 작성해주세요.

[Git 변경 내용]
사용자 로그인 기능 추가
로그인 정보 유효성 검사 추가
로그인 실패 오류 메시지 추가

[출력 형식]
PR 제목

## Why
- 

## What
- 

## How to Test
- 
```

- 실제 Claude API로 PR 설명 생성

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from prompt import create_pr_prompt; from ai_client import generate_text; diff='사용자  로그인 기능 추가\n로그인 정보 유효성 검사 추가\n로그인 실패 오류 메시지 추가'; prompt=create_pr_prompt(diff); print('AI PR 설명 생성 결과:'); print(generate_text(prompt=prompt, model='claude-sonnet-4', max_tokens=1024, temperature=0.2))"
AI PR 설명 생성 결과:
# 사용자 로그인 기능 및 유효성 검사 구현

## Why
- 사용자가 안전하게 계정에 접근할 수 있는 로그인 기능이 필요합니다
- 잘못된 정보로 로그인을 시도하는 경우를 사전에 방지하기 위해 유효성 검사가 필요합니다
- 로그인 실패 시 사용자에게 명확한 오류 메시지를 제공하여 문제 상황을 이해하도록 도와야 합니다

## What
- 사용자가 아이디와 비밀번호를 입력하여 로그인할 수 있는 기능을 추가했습니다
- 로그인 시도 전에 입력된 정보(아이디, 비밀번호 형식 등)의 유효성을 검사하는 로직을 구현했습니다
- 로그인 실패 시 사용자에게 구체적인 오류 메시지(예: "아이디 또는 비밀번호가 일치하지 않습니다")를 표시하도록 추가했습니다

## How to Test
- 올바른 아이디와 비밀번호를 입력하여 로그인이 정상적으로 진행되는지 확인해주세요
- 빈 칸이나 잘못된 형식의 정보를 입력했을 때 유효성 검사 오류 메시지가 표시되는지 확인해주세요
- 존재하지 않는 아이디나 잘못된 비밀번호로 로그인을 시도했을 때 적절한 오류 메시지가 표시되는지 확인해주세요
```

- 빈 변경 내용 테스트

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from prompt import create_pr_prompt; print(create_pr_prompt(''))"

다음 Git 변경 내용을 분석하여 Pull Request 설명을 작성해주세요.

[작성 규칙]
1. PR 제목을 명확하고 간결하게 작성해주세요.
2. PR 제목은 최대 80자를 넘지 않도록 해주세요.
3. 다음 세 가지 항목을 반드시 포함해주세요.
   - Why: 이 기능이나 변경이 필요한 이유
   - What: 실제로 변경하거나 추가한 내용
   - How to Test: 변경 사항을 확인하는 테스트 방법
4. 각 항목에는 3개 이상의 bullet point를 작성해주세요.
5. Git 변경 내용에 없는 사실을 임의로 만들어내지 마세요.
6. 초보 개발자도 이해할 수 있도록 작성해주세요.

[Git 변경 내용]


[출력 형식]
PR 제목

## Why
- 

## What
- 

## How to Test
- 
```

- 잘못된 모델명으로 API 오류 테스트

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from ai_client import generate_text; from prompt import create_pr_prompt
try:
    print(generate_text(create_pr_prompt('로그인 기능 추가'), model='잘못된모델명', max_tokens=300, temperature=0.2))
except RuntimeError as e:
    print('PR API 오류 처리 결과:')
    print(e)"
PR API 오류 처리 결과:
API 서버 오류가 발생했습니다. 상태 코드: 404, 상세 내용: {"type":"error","error":{"type":"not_found_error","message":"Model not found.","request_id":"pub-3e1656fb27064d1a9ccf6789efd0abe6"},"request_id":"pub-3e1656fb27064d1a9ccf6789efd0abe6"}
```

#### ④ 구현 및 테스트 결과
- create_pr_prompt() 함수 구현
- PR 프롬프트 생성 및 Git 변경 내용 삽입 테스트 성공
- 파이썬 문법 검사 성공
- 실제 Claude API를 이용한 PR 설명 생성 성공
- PR 제목 생성 성공
- Why, What, How to Test 세 가지 항목 생성 확인
- 각 항목에 3개 이상의 bullet point 생성 확인
- 빈 Git 변경 내용 입력 시 함수 실행 확인
- 잘못된 모델명 입력에 따른 API 오류 처리 확인

**현재 구현 범위 및 한계**
- PR 제목과 설명 생성을 위한 프롬프트 작성 및 AI 응답 생성까지 구현
- PR 제목 80자 제한 및 필수 항목을 실제로 검사하는 검증 기능은 미구현
- 빈 Git 변경 내용 사전 차단 기능은 미구현
- GitHub에 PR을 자동 등록하는 기능은 미구현

<br><br>

## 10. 검증 (Validation)

##### AI가 생성한 Commit 메시지와 Pull Request 설명이 정해진 작성 규칙을 충족하는지 검사하는 기능을 구현했습니다.

#### ① 구현 파일: validator.py
- validator.py : AI 생성 결과의 형식과 길이 검증
- Commit 메시지 제목 길이 검사
- Pull Request 제목 길이 검사
- Pull Request 설명의 필수 항목 및 bullet point 개수 검사

#### ② Commit 메시지 검증

```python
def validate_commit_message(message):
    """Commit 메시지의 제목 길이를 검사한다."""

    if not message.strip(): # 메시지가 비어 있으면 False 반환
        return False

    title = message.splitlines()[0].strip() # 첫 번째 줄을 제목으로 추출

    if len(title) > 72: # 제목이 72자를 초과하면 False
        return False

    return True # 모든 조건을 통과하면 True 반환
```

- 제목 테스트(정상적인, 72자를 초과, 빈 메시지) 
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from validator import validate_commit_message; print(validate_commit_message('feat: 로그인 기능 추가'))"
True
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from validator import validate_commit_message; print(validate_commit_message('feat: ' + '로그인기능추가' * 10))"
False
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from validator import validate_commit_message; print(validate_commit_message(''))"
False
```

#### ③ Pull Request 제목 검증

```python
def validate_pr_title(title):
    """Pull Request 제목의 길이를 검사한다."""

    if not title.strip():  # PR 제목이 비어 있으면 False 반환
        return False

    if len(title.strip()) > 80:  # PR 제목이 80자를 초과하면 False 반환
        return False

    return True  # 모든 조건을 통과하면 True 반환
```

- PR 제목 테스트(정상적인, 80자를 초과)
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from validator import validate_pr_title; print(validate_pr_title('사용자 로그인 기능 구현'))"
True
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from validator import validate_pr_title; print(validate_pr_title('로그인기능 추가' * 12))"
False
```

#### ④ Pull Request 설명 검증

```python
def validate_pr_description(description):
    """PR 설명의 필수 항목과 bullet point 개수를 검사한다."""

    # PR 설명에 반드시 포함되어야 하는 세 가지 항목
    required_sections = [
        "## Why",
        "## What",
        "## How to Test"
    ]

    # 필수 항목을 하나씩 검사 (i는 순서 번호, section은 항목 제목)
    for i, section in enumerate(required_sections):

        # 필수 항목이 설명에 없으면 False 반환
        if section not in description:
            return False

        # 해당 항목 제목 다음부터의 내용을 추출
        section_content = description.split(section, 1)[1]

        # 마지막 항목이 아니라면 다음 항목 제목 전까지만 내용 추출
        if i < len(required_sections) - 1:
            next_section = required_sections[i + 1]  # 다음 항목 제목 가져오기
            section_content = section_content.split(next_section, 1)[0]

        # 해당 항목에서 '- '로 시작하는 bullet point 개수 계산
        bullet_count = sum(
            1 for line in section_content.splitlines()
            if line.strip().startswith("- ")
        )

        # bullet point가 3개 미만이면 False 반환
        if bullet_count < 3:
            return False

    # 모든 필수 항목과 bullet point 개수 조건을 통과하면 True 반환
    return True
```

- PR 필수 항목 테스트 
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from validator import validate_pr_description; description='## Why\n- 이유\n## What\n- 변경 내용\n## How to Test\n- 테스트 방법'; print(validate_pr_description(description))"
True

((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c "from validator import validate_pr_description; description='## Why\n- 이유\n## How to Test\n- 테스트 방법'; print(validate_pr_description(description))"

False
```

#### ⑤ 문법 검사

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -m py_compile validator.py
((.venv) ) son1732321732@c4r3s8 ai_api % 
```

#### ⑥ 기능 테스트
- PR Bullet point 개수 검증
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c 'from validator import validate_pr_description; text = """## Why
- 이유 1
- 이유 2
- 이유 3

## What
- 변경 1
- 변경 2
- 변경 3

## How to Test
- 테스트 1
- 테스트 2
- 테스트 3
"""; print(validate_pr_description(text))'
True
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c 'from validator import validate_pr_description; text = """
## Why
- 이유 1
- 이유 2
- 이유 3

## What
- 변경 1
- 변경 2

## How to Test
- 테스트 1
- 테스트 2
- 테스트 3
"""; print(validate_pr_description(text))'
False
((.venv) ) son1732321732@c4r3s8 ai_api % python3 -c 'from validator import validate_pr_description; text = """## Why
- 이유 1
- 이유 2
- 이유 3

## What
- 변경 1
- 변경 2
- 변경 3
"""; print(validate_pr_description(text))'
False
```

#### ⑦ 테스트 결과
- Commit 메시지 제목 길이 및 빈 문자열 검사 기능 구현
- PR 제목 길이 및 빈 문자열 검사 기능 구현
- PR 설명의 필수 항목 존재 여부 검사 기능 구현
- 각 항목의 bullet point 최소 3개 여부 검사 기능 구현
- 문법 검사 및 PR 설명 검증 테스트 통과

<br><br>

## 11. 통합 테스트(Integration Test)

##### 프로젝트의 각 모듈을 연결하여 AI Commit Message & PR Description Generator가 하나의 CLI 도구로 작동하도록 통합 테스트를 진행합니다.

#### ① 미실행 파일별 테스트 기능 검증

- test_ai_validation.py : Claude API를 실제 호출하고, 응답에서 PR 제목과 설명을 분리하여 검증

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 test_ai_validation.py
======================================================================
AI API + Output Validation 통합 테스트
======================================================================

1. PR 프롬프트 생성
✓ 성공

2. Claude API 호출
✓ 성공

3. AI 응답
----------------------------------------------------------------------
# 사용자 로그인 기능 및 유효성 검사 구현

## Why
- 사용자가 안전하게 애플리케이션에 접근할 수 있는 로그인 기능이 필요합니다
- 잘못된 로그인 정보 입력을 사전에 방지하기 위해 유효성 검사가 필수적입니다
- 로그인 실패 시 사용자에게 명확한 오류 메시지를 제공하여 사용성을 개선해야 합니다

## What
- src/login.py 파일에 사용자 로그인 기능을 새로 추가했습니다
- 로그인 시 입력된 정보(아이디, 비밀번호 등)의 유효성을 검사하는 로직을 구현했습니다
- 로그인 실패 시 사용자가 이해하기 쉬운 오류 메시지를 표시하도록 추가했습니다

## How to Test
- 올바른 사용자 정보로 로그인을 시도하여 정상적으로 로그인되는지 확인해주세요
- 빈 입력값이나 잘못된 형식의 정보로 로그인을 시도하여 유효성 검사가 작동하는지 확인해주세요
- 존재하지 않는 사용자 정보로 로그인을 시도하여 적절한 오류 메시지가 표시되는지 확인해주세요
----------------------------------------------------------------------

4. Output Validation
----------------------------------------------------------------------
PR 제목 검증: True
PR 설명 검증: True
✓ 전체 검증 성공

======================================================================
통합 테스트 완료!
======================================================================
```

- test_parameters.py : AI API의 max_tokens와 프롬프트 내용을 조절하여 AI 응답의 길이와 상세 수준이 어떻게 달라지는지 확인

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 test_parameters.py
... # 너무 길어서 생략
Working Directory  →  Staging Area  →  Repository
   단어 수: 90

======================================================================
✅ 결론: max_tokens와 프롬프트를 함께 조절하면 출력을 최적화할 수 있습니다.
======================================================================


🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉

모든 테스트 완료!
API 호출 성공적으로 완료되었습니다.
```

**max_tokens 변경에 따른 출력 길이 비교**
  - 50 tokens: 13단어 출력 <dr>
  - 150 tokens: 45단어 출력 <dr>
  - 500 tokens: 152단어 출력<dr>

**프롬프트 상세 수준 변경 테스트**
  - 간단한 프롬프트: 28단어 출력(max_tokens:100)<dr>
  - 상세한 프롬프트: 100단어 출력(max_tokens:300)<dr>

**max_tokens와 프롬프트 조합 테스트**
  - 짧고 단순한 프롬프트 : 25단어 출력(max_tokens:80) <dr>
  - 길고 상세한 프롬프트 : 90단어 출력(max_tokens:300)<dr>


- test_security.py :  AI API에 Git 변경 내용을 전달하기 전에 민감정보를 보호하고 입력 데이터의 크기를 제한하는 기능을 검증

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 test_security.py
======================================================================
Security 통합 테스트
======================================================================

1. mask_sensitive_data() 테스트
----------------------------------------------------------------------
원본 내용: api_key=abc123 password=pass123 token=xyz789
마스킹 결과: api_key=[MASKED] password=[MASKED] token=[MASKED]
✓ 성공

2. limit_diff_size() 테스트
----------------------------------------------------------------------
원본 글자 수: 20
제한된 결과:
AAAAAAAAAA

[Diff 내용이 길어 일부 생략되었습니다.]
✓ 성공

3. confirm_safe_mode() 테스트
----------------------------------------------------------------------
변경 내용을 AI API로 전송하시겠습니까? (y/n): y
승인 결과: True
✓ 전송 승인

======================================================================
Security 테스트 완료!
======================================================================
```
**테스트 결과:**
  민감정보 마스킹: api_key, password, token 등이 [MASKED]로 처리됨<dr>
  Diff 크기 제한: 20글자 → 10글자로 제한됨<dr>
  사용자 승인 프롬프트: 사용자 입력(y/n)에 따라 승인/거부 결정
<dr>

#### ② 테스트 실행 완료

| 테스트 파일 | Git 변경 상태 및 파일 내용 수집 | 테스트 실행 결과 |
|---|---|---|
| test_git_integration.py | Git 변경 상태 및 파일 내용 수집 | 실행 완료 |
| test_api.py | AI API 호출 및 응답 생성 | 실행 완료 |
| test_parameters.py | API 파라미터 및 프롬프트 조절 | 실행 완료 |
| test_ai_validation.py | AI 생성 PR 제목 및 설명 검증 | 실행 완료 |
| test_prompt.py | Commit 및 PR 프롬프트 생성 | 실행 완료 |
| test_security.py | 민감정보 마스킹 및 Diff 크기 제한 | 실행 완료 |
<dr>

#### ③ main.py Git 변경 내용 수집 테스트

- python3 -m py_compile main.py : 메인 실행 파일에서 Git 변경 내용 수집 모듈을 호출하고 결과를 출력하는지 확인합니다.
```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 main.py
======================================================================
AI Commit Message & PR Description Generator
======================================================================

[1단계] Git 변경 내용 수집
✓ Git 변경 내용 수집 성공
- Status: 85 bytes
- Diff: 3781 bytes
- Untracked: 3개 파일
```
**테스트 결과:**
  main.py 문법 검사 통과<dr>
  Git 변경 상태 수집 성공<dr>
  Git Diff 수집 성공<dr>
  Untracked 파일 3개 확인<dr>
<dr>

#### ④ Pull Request 설명 검증
- Git 변경 내용 수집부터 보안 처리, AI API 호출, Commit 메시지 및 PR 설명 생성, 출력 결과 검증까지 전체 실행 흐름이 정상적으로 작동하는지 확인

```zsh
((.venv) ) son1732321732@c4r3s8 ai_api % python3 main.py
======================================================================
AI Commit Message & PR Description Generator
======================================================================

[1단계] Git 변경 내용 수집
✓ Git 변경 내용 수집 성공
- Status: 22 bytes
- Diff: 12705 bytes
- Untracked: 0개 파일

[2단계] 보안 처리
✓ 민감정보 마스킹 완료
✓ Diff 크기 제한 적용 완료

[3단계] AI API 전송 승인
변경 내용을 AI API로 전송하시겠습니까? (y/n): y
✓ AI API 전송 승인

[4단계] Commit 메시지 생성
✓ Commit 메시지 생성 완료

[생성된 Commit 메시지]
docs: README 구조 정리 및 테스트 결과 재구성

본문:
- 프로젝트 디렉토리 구조 포맷 정렬 (들여쓰기 통일)
- 테스트 파일 목록 추가 (test_git_integration.py 등 6개)
- 통합 테스트 섹션 재구성 (실행 완료 테이블을 뒤로 이동)
- 테스트 결과 요약 포맷 개선 (마크다운 리스트 적용)
- test_parameters.py 상세 출력 내용 축약
- main.py 테스트 섹션 추가 및 결과 정리
✓ Commit 메시지 검증 통과

[5단계] Pull Request 설명 생성
✓ PR 설명 생성 완료

[생성된 PR 설명]
# README 및 main.py 통합 테스트 문서 정리

## Why
- 프로젝트의 통합 테스트 섹션이 길고 복잡하여 핵심 내용을 파악하기 어려웠습니다.
- 테스트 파일별 기능과 실행 결과를 명확하게 구분하여 문서의 가독성을 높일 필요가 있었습니다.
- main.py에서 보안, 프롬프트, AI 클라이언트, 검증 모듈을 실제로 사용하도록 구현하여 통합 테스트의 완성도를 높여야 했습니다.

## What
- **README.md 파일 구조 정리**: 프로젝트 디렉토리 구조의 들여쓰기를 일관되게 정렬하고, 새로운 테스트 파일 5개(test_git_integration.py, test_api.py, test_parameters.py, test_ai_validation.py, test_prompt.py, test_security.py)를 추가했습니다.
- **통합 테스트 섹션 재구성**: 기존의 "테스트 실행 완료" 섹션을 "미실행 파일별 테스트 기능 검증"으로 변경하고, 과도하게 긴 테스트 출력 결과를 요약본으로 축약했습니다.
- **테스트 결과 표 추가**: 6개 테스트 파일의 기능과 실행 결과를 한눈에 볼 수 있는 표를 추가하여 문서 구조를 개선했습니다.
- **main.py 기능 확장**: security, prompt, ai_client, validator 모듈을 import하고, 실제 보안 검증, 프롬프트 생성, AI 응답 생성, 결과 검증 로직을 추가했습니다.

## How to Test
- README.md의 "10. 통합 테스트(Integration Test)" 섹션을 읽고, 테스트 파일별 기능 설명과 결과 표가 명확하게 표시되는지 확인합니다.
- `python3 main.py` 명령어를 실행하여 Git 변경 사항이 수집되고, 보안 검증 및 프롬프트 생성이 정상 작동하는지 확인합니다.
- 각 테스트 파일(test_git_integration.py, test_api.py, test_parameters.py, test_ai_validation.py, test_prompt.py, test_security.py)을 개별 실행하여 모든 테스트가 "실행 완료" 상태인지 검증합니다.

[6단계] Output Validation
PR 제목 검증: True
PR 설명 검증: True
✓ PR 설명 검증 통과

======================================================================
전체 프로그램 실행 완료
======================================================================
```

**테스트 결과:**
  Git 변경 내용 수집 성공<dr>
  민감정보 마스킹 및 Diff 크기 제한 적용<dr>
  사용자 승인 후 AI API 호출 성공<dr>
  Commit 메시지 생성 및 검증 통과<dr>
  PR 설명 생성 및 검증 통과<dr>

![Main.py Workflow](images/Main.py%20Workflow.png)