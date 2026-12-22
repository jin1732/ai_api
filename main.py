
"""
AI Commit Message & PR Description Generator
메인 실행 파일
"""

from git_utils import get_git_changes
from security import (
    confirm_safe_mode,
    mask_sensitive_data,
    limit_diff_size
)
from prompt import (
    create_commit_prompt,
    create_pr_prompt
)
from ai_client import generate_text
from validator import (
    validate_commit_message,
    validate_pr_title,
    validate_pr_description
)


def main():
    """프로그램의 전체 실행 흐름을 관리한다."""

    print("=" * 70)
    print("AI Commit Message & PR Description Generator")
    print("=" * 70)

    # 1. Git 변경 내용 수집
    print("\n[1단계] Git 변경 내용 수집")

    try:
        changes = get_git_changes()

        if not changes:
            print("Git 변경 사항이 없습니다.")
            return

        print("✓ Git 변경 내용 수집 성공")

        print(f"- Status: {len(changes['status'])} bytes")
        print(f"- Diff: {len(changes['diff'])} bytes")
        print(f"- Untracked: {len(changes['untracked'])}개 파일")

    except Exception as e:
        print(f"Git 변경 내용 수집 실패: {e}")
        return

    # 2. Git 변경 내용 통합 및 보안 처리
    print("\n[2단계] 보안 처리")

    combined_diff = (
        f"[Git Status]\n{changes['status']}\n\n"
        f"[Git Diff]\n{changes['diff']}\n\n"
        "[Untracked Files]\n"
    )

    for file_info in changes["untracked"]:
        combined_diff += (
            f"\n[파일명] {file_info['file']}\n"
            f"{file_info['content']}\n"
        )

    safe_diff = mask_sensitive_data(combined_diff)
    safe_diff = limit_diff_size(safe_diff)

    print("✓ 민감정보 마스킹 완료")
    print("✓ Diff 크기 제한 적용 완료")

    # 3. 사용자 승인
    print("\n[3단계] AI API 전송 승인")

    if not confirm_safe_mode():
        print("AI API 전송을 취소했습니다.")
        return

    print("✓ AI API 전송 승인")

    # 4. Commit 메시지 생성
    print("\n[4단계] Commit 메시지 생성")

    try:
        commit_prompt = create_commit_prompt(safe_diff)

        commit_message = generate_text(
            commit_prompt,
            max_tokens=500,
            temperature=0.2
        )

        print("✓ Commit 메시지 생성 완료")
        print("\n[생성된 Commit 메시지]")
        print(commit_message)

        if validate_commit_message(commit_message):
            print("✓ Commit 메시지 검증 통과")
        else:
            print("✗ Commit 메시지 검증 실패")

    except Exception as e:
        print(f"Commit 메시지 생성 실패: {e}")
        return

    # 5. Pull Request 설명 생성
    print("\n[5단계] Pull Request 설명 생성")

    try:
        pr_prompt = create_pr_prompt(safe_diff)

        pr_description = generate_text(
            pr_prompt,
            max_tokens=1500,
            temperature=0.2
        )

        print("✓ PR 설명 생성 완료")
        print("\n[생성된 PR 설명]")
        print(pr_description)

        # PR 제목 추출
        pr_lines = [
            line.strip()
            for line in pr_description.strip().splitlines()
            if line.strip()
        ]

        if not pr_lines:
            print("✗ PR 제목이 없습니다.")
            return

        pr_title = pr_lines[0]

        if pr_title.startswith("# "):
            pr_title = pr_title[2:].strip()

        # 6. 출력 결과 검증
        print("\n[6단계] Output Validation")

        title_valid = validate_pr_title(pr_title)
        description_valid = validate_pr_description(pr_description)

        print(f"PR 제목 검증: {title_valid}")
        print(f"PR 설명 검증: {description_valid}")

        if title_valid and description_valid:
            print("✓ PR 설명 검증 통과")
        else:
            print("✗ PR 설명 검증 실패")

    except Exception as e:
        print(f"PR 설명 생성 실패: {e}")
        return

    # 7. 최종 결과
    print("\n" + "=" * 70)
    print("전체 프로그램 실행 완료")
    print("=" * 70)


if __name__ == "__main__":
    main()
