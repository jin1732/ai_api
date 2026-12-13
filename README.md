AI 기반 Git 커밋/PR 자동 생성기 (AI API Mission)

이 프로젝트는 Anthropic Claude API를 활용하여 git diff 결과를 입력으로 받아 커밋 메시지와 Pull Request 초안을 자동 생성하는 Python CLI 도구입니다. 단순 API 호출을 넘어, 프롬프트 설계를 통해 AI 결과물의 품질을 직접 제어하고 Git 자동화 흐름을 하나로 연결하는 경험을 제공합니다.



1. 실행 환경

Language: Python 3.12.13
AI SDK: Anthropic Python SDK 2.20.0
AI Model: claude-sonnet-4 (기본값, CLI 옵션으로 변경 가능)
OS: macOS 14 Sonoma (darwin 24.6.0)
Shell: zsh
IDE: Visual Studio Code 1.112.0
Git: 2.53.0
Package Manager: pip 26.0
Python: 3.12.13
anthropic SDK: 2.20.0
git version 2.53.0



2. 사전 준비: 개발 환경 구성 (0단계)

① Python 3.12 설치 확인

터미널에서 아래 명령어로 Python 버전을 확인한다.

python3.12 --version

출력 결과
_ Python 3.12.13
_ 경로: /usr/local/bin/python3.12

Python 3.10 미만 버전은 이 프로젝트를 지원하지 않는다.
Homebrew로 Python 3.12를 설치하려면 아래 명령어를 사용한다.

brew install python@3.12

② Git 설치 확인

git --version

출력 결과
_ git version 2.53.0
_ Git이 초기화된 디렉토리에서 CLI를 실행해야 한다.

③ 프로젝트 클론 및 가상환경 생성

저장소를 클론한다.

git clone <저장소 URL>
cd ai_api

Python 3.12 가상환경을 생성하고 활성화한다.

python3.12 -m venv .venv
source .venv/bin/activate    # macOS / Linux
.venv\Scripts\activate       # Windows

의존 패키지를 설치한다.

pip install -r requirements.txt

설치 확인
_ 패키지: anthropic 2.20.0
_ requirements.txt 에 명시된 버전 이상이 설치되면 정상이다.

④ 환경변수(API Key) 설정

Anthropic API Key를 환경변수로 설정한다. 코드에 직접 입력하지 않는다.

export ANTHROPIC_API_KEY="sk-ant-..."    # macOS / Linux (임시 설정)

매 터미널 세션마다 재설정하지 않으려면 셸 설정 파일에 추가한다.

echo 'export ANTHROPIC_API_KEY="sk-ant-..."' >> ~/.zshrc
source ~/.zshrc

또는 프로젝트 루트에 .env 파일을 생성한다. (.env는 .gitignore에 포함되어 있어 저장소에 커밋되지 않는다.)

ANTHROPIC_API_KEY=sk-ant-...

API Key 발급 경로
_ Anthropic Console: https://console.anthropic.com/settings/api-keys
_ 계정 가입 후 API Key 섹션에서 새 키를 생성한다.

⑤ 환경 설정 최종 확인

아래 명령어로 환경이 정상적으로 구성되었는지 확인한다.

python3.12 -c "
import sys, subprocess, anthropic
print('Python:', sys.version.split()[0])
print('anthropic SDK:', anthropic.__version__)
result = subprocess.run(['git', '--version'], capture_output=True, text=True)
print(result.stdout.strip())
print('환경 확인 완료')
"

정상 출력 결과
_ Python: 3.12.13
_ anthropic SDK: 2.20.0
_ git version 2.53.0
_ 환경 확인 완료
