
"""
Prompt 통합 테스트 파일
prompt.py의 Commit 및 PR 프롬프트 생성 함수를 테스트한다.
"""

from prompt import create_commit_prompt, create_pr_prompt

# 테스트용 Git 변경 내용
diff = """
src/login.py
+ 로그인 기능 추가
+ 아이디와 비밀번호 유효성 검사 추가
+ 로그인 실패 오류 메시지 추가
"""

print("=" * 70)
print("Prompt 통합 테스트")
print("=" * 70)
print()

# 1. Commit 프롬프트 테스트
print("1. create_commit_prompt() 테스트")
print("-" * 70)

try:
    commit_prompt = create_commit_prompt(diff)

    if commit_prompt and diff in commit_prompt:
        print("✓ 성공")
        print("Commit 프롬프트 생성 확인")
    else:
        print("✗ 실패")

except Exception as e:
    print(f"✗ 실패: {e}")

print()

# 2. PR 프롬프트 테스트
print("2. create_pr_prompt() 테스트")
print("-" * 70)

try:
    pr_prompt = create_pr_prompt(diff)

    if pr_prompt and diff in pr_prompt:
        print("✓ 성공")
        print("PR 프롬프트 생성 확인")
    else:
        print("✗ 실패")

except Exception as e:
    print(f"✗ 실패: {e}")

print()

print("=" * 70)
print("Prompt 테스트 완료!")
print("=" * 70)
