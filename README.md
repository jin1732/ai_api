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

- ① Anthropic Console 계정 준비
- ② Anthropic API Key 발급
- ③ Python 가상환경(.venv) 구성
- ④ requirements.txt 작성
- ⑤ Anthropic Python SDK 설치
- ⑥ .env 파일 생성 및 API Key 환경변수 설정
- ⑦ .gitignore에 .env, .venv 등록
- ⑧ Claude API 연결 테스트

- 추가 문구 
