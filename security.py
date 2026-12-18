import re

def confirm_safe_mode():
    """AI API에 변경 내용을 전송하기 전에 사용자 확인을 받는다."""
    answer = input(
        "변경 내용을 AI API로 전송하시겠습니까? (y/n): "
    ).strip().lower()

    if answer == "y":
        return True

    return False

def mask_sensitive_data(text):
    """텍스트에 포함된 민감정보를 마스킹한다."""

    patterns = [
        r'(?i)(api_key\s*[:=]\s*)[^\s,;]+',
        r'(?i)(password\s*[:=]\s*)[^\s,;]+',
        r'(?i)(token\s*[:=]\s*)[^\s,;]+',
    ]

    for pattern in patterns:
        text = re.sub(pattern, r'\1[MASKED]', text)

    return text


def limit_diff_size(diff, max_chars=10000):
    """Git diff의 최대 전송 문자 수를 제한한다."""

    if len(diff) > max_chars:
        return diff[:max_chars] + "\n\n[Diff 내용이 길어 일부 생략되었습니다.]"

    return diff
