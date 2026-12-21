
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
