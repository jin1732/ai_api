
"""
Security 통합 테스트 파일
security.py의 모든 함수를 테스트하고 결과를 출력한다.
"""

from security import (
    confirm_safe_mode,
    mask_sensitive_data,
    limit_diff_size
)

print("=" * 70)
print("Security 통합 테스트")
print("=" * 70)
print()

# 1. 민감정보 마스킹 테스트
print("1. mask_sensitive_data() 테스트")
print("-" * 70)

text = "api_key=abc123 password=pass123 token=xyz789"
masked_text = mask_sensitive_data(text)

print("원본 내용:", text)
print("마스킹 결과:", masked_text)

if "[MASKED]" in masked_text and "abc123" not in masked_text:
    print("✓ 성공")
else:
    print("✗ 실패")

print()

# 2. Git Diff 전송량 제한 테스트
print("2. limit_diff_size() 테스트")
print("-" * 70)

diff = "A" * 20
limited_diff = limit_diff_size(diff, max_chars=10)

print("원본 글자 수:", len(diff))
print("제한된 결과:")
print(limited_diff)

if limited_diff.startswith("A" * 10):
    print("✓ 성공")
else:
    print("✗ 실패")

print()

# 3. 사용자 전송 승인 테스트
print("3. confirm_safe_mode() 테스트")
print("-" * 70)

approval = confirm_safe_mode()

print("승인 결과:", approval)

if approval:
    print("✓ 전송 승인")
else:
    print("✓ 전송 거부")

print()

print("=" * 70)
print("Security 테스트 완료!")
print("=" * 70)
