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
├── ai_client.py          # Claude API 연결 및 응답 처리
├── git_utils.py          # Git 변경 사항 수집
├── main.py               # 프로그램 실행 및 전체 기능 제어
├── prompt.py             # AI에게 전달할 프롬프트 작성 및 관리
├── validator.py          # AI 생성 커밋 메시지와 PR 설명 검증
├── test_api.py           # Claude API 연결 테스트
├── requirements.txt      # Python 패키지 목록
└── README.md             # 프로젝트 소개 및 설치·실행 방법 안내
```


