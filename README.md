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

<br><br>

>## 3. 프로젝트 구조 확인

```zsh
ai_api/
├── .env                  # API Key 및 API 접속 주소 저장 (Git 제외)
├── .env.example          # 환경변수 설정 예시
├── .gitignore            # Git 제외 파일 및 폴더 설정
├── .venv/                # Python 가상환경 (Git 제외)
├── git_utils.py          # Git 변경 사항 수집
├── security.py           # 보안 기능 구현 (신규)
├── ai_client.py          # Claude API 연결 및 응답 처리
├── main.py               # 프로그램 실행 및 전체 기능 제어
├── prompt.py             # AI에게 전달할 프롬프트 작성 및 관리
├── validator.py          # AI 생성 커밋 메시지와 PR 설명 검증
├── test_api.py           # Claude API 연결 테스트
├── requirements.txt      # Python 패키지 목록
└── README.md             # 프로젝트 소개 및 설치·실행 방법 안내
```

<br><br>

>## 4. Git Integration

#### ① 구현 파일: git_utils.py

##### Git 저장소에서 커밋되지 않은 변경 사항을 수집하여 AI가 Commit 메시지와 Pull Request 설명을 생성할 수 있도록 데이터를 준비합니다.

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

>## 5. Security - 민감정보 보호

#### ① 구현 파일: security.py

##### Git 변경 내용을 AI API로 전달하기 전에 민감정보를 보호하고, 전송량을 제한하며, 사용자의 전송 승인을 받는 보안 기능을 구현합니다.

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
son1732321732@c4r3s8 ai_api % python3 -c "from security import confirm_safe_mode; print(confirm_safe_mode())"
변경 내용을 AI API로 전송하시겠습니까? (y/n): y
True
son1732321732@c4r3s8 ai_api % python3 -c "from security import confirm_safe_mode; print(confirm_safe_mode())"
변경 내용을 AI API로 전송하시겠습니까? (y/n): n
False
son1732321732@c4r3s8 ai_api % 
```

#### ③ 민감정보 마스킹
- mask_sensitive_data(text) : 텍스트에 포함된 민감정보 보호
- 정규표현식(re)을 이용한 민감정보 패턴 검색
- API_KEY, password, token 값 마스킹
- 마스킹 결과를 [MASKED]로 표시

**민감정보 마스킹 테스트**
```zsh
son1732321732@c4r3s8 ai_api % python3 -c "from security import mask_sensitive_data; print(mask_sensitive_data('API_KEY=sk-ant-123456 password=mysecret123 token=abc123'))"
API_KEY=[MASKED] password=[MASKED] token=[MASKED]
```

#### ④ Diff 전송량 제한
- limit_diff_size(diff, max_chars=10000) : Git Diff 최대 문자 수 제한
- 기본 최대 길이 10,000자 설정
- 제한된 길이를 초과하면 앞부분만 유지
- 생략된 내용에 안내 문구 추가

**Diff 전송량 제한 테스트**
```zsh
son1732321732@c4r3s8 ai_api % python3 -c "from security import limit_diff_size; result = limit_diff_size('A' * 20, max_chars=10); print(result)"
AAAAAAAAAA

[Diff 내용이 길어 일부 생략되었습니다.]
```

#### ⑤ 구현 결과
- Safe Mode 허용 및 거부 테스트 성공
- API Key, Password, Token 마스킹 테스트 성공
- Diff 최대 문자 수 제한 테스트 성공
- 생략된 내용에 안내 문구 추가

**보안 기능 통합 테스트**
```zsh
son1732321732@c4r3s8 ai_api % python3 -c "from security import confirm_safe_mode, mask_sensitive_data, limit_diff_size; print('1. Safe Mode:', confirm_safe_mode()); print('2. Masking:', mask_sensitive_data('API_KEY=secret123 password=abc123 token=xyz789')); print('3. Diff Limit:', limit_diff_size('A' * 20, max_chars=10))"
변경 내용을 AI API로 전송하시겠습니까? (y/n): y
1. Safe Mode: True
2. Masking: API_KEY=[MASKED] password=[MASKED] token=[MASKED]
3. Diff Limit: AAAAAAAAAA

[Diff 내용이 길어 일부 생략되었습니다.]
```