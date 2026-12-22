def validate_commit_message(message):
    """Commit 메시지의 제목 길이를 검사한다."""

    if not message.strip(): # 메시지가 비어 있으면 False 반환
        return False

    title = message.splitlines()[0].strip() # 첫 번째 줄을 제목으로 추출

    if len(title) > 72: # 제목이 72자를 초과하면 False
        return False

    return True # 모든 조건을 통과하면 True 반환


def validate_pr_title(title):
    """Pull Request 제목의 길이를 검사한다."""

    if not title.strip():  # PR 제목이 비어 있으면 False 반환
        return False

    if len(title.strip()) > 80:  # PR 제목이 80자를 초과하면 False 반환
        return False

    return True  # 모든 조건을 통과하면 True 반환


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

