
"""
AI API와 Output Validation 통합 테스트
Claude가 생성한 PR 결과를 validator.py로 검사한다.
"""

from prompt import create_pr_prompt
from ai_client import generate_text
from validator import validate_pr_title, validate_pr_description


# 테스트용 Git 변경 내용
diff = """
src/login.py
+ 로그인 기능 추가
+ 로그인 정보 유효성 검사 추가
+ 로그인 실패 오류 메시지 추가
"""

print("=" * 70)
print("AI API + Output Validation 통합 테스트")
print("=" * 70)
print()

try:
    # 1. PR 프롬프트 생성
    print("1. PR 프롬프트 생성")
    pr_prompt = create_pr_prompt(diff)
    print("✓ 성공")
    print()

    # 2. Claude API 호출
    print("2. Claude API 호출")
    response = generate_text(
        prompt=pr_prompt,
        model="claude-sonnet-4",
        max_tokens=1500,
        temperature=0.2
    )
    print("✓ 성공")
    print()

    # 3. AI 응답 출력
    print("3. AI 응답")
    print("-" * 70)
    print(response)
    print("-" * 70)
    print()

    # 4. PR 제목 추출
    lines = response.strip().splitlines()

    pr_title = lines[0].strip()

    if pr_title.startswith("# "):
        pr_title = pr_title[2:].strip()

    # 5. PR 설명 검증
    print("4. Output Validation")
    print("-" * 70)

    title_result = validate_pr_title(pr_title)
    description_result = validate_pr_description(response)

    print("PR 제목 검증:", title_result)
    print("PR 설명 검증:", description_result)

    if title_result and description_result:
        print("✓ 전체 검증 성공")
    else:
        print("✗ 검증 실패")

except Exception as e:
    print("✗ 통합 테스트 실패:", e)

print()
print("=" * 70)
print("통합 테스트 완료!")
print("=" * 70)
