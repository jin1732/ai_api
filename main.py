
"""
AI Commit Message & PR Description Generator
메인 실행 파일
"""

import argparse
import sys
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
from ai_client import generate_text, get_api_call_count, reset_api_call_count
from validator import (
    validate_commit_message,
    validate_pr_title,
    validate_pr_description
)


def print_header(title):
    """헤더를 출력한다."""
    print("\n" + "━" * 70)
    print(f"📌 {title}")
    print("━" * 70)


def print_separator():
    """구분선을 출력한다."""
    print("─" * 70)


def print_step(step_num, title):
    """단계 제목을 출력한다."""
    print(f"\n[{step_num}단계] {title}")


def generate_commit_message(safe_diff, model, temperature, max_tokens):
    """Commit 메시지를 생성한다."""
    print_step(1, "Commit 메시지 생성")

    try:
        commit_prompt = create_commit_prompt(safe_diff)

        commit_message = generate_text(
            commit_prompt,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature
        )

        print("✓ Commit 메시지 생성 완료")
        print_header("생성된 Commit 메시지")
        print(commit_message)
        print_separator()

        if validate_commit_message(commit_message):
            print("✓ Commit 메시지 검증 통과")
        else:
            print("✗ Commit 메시지 검증 실패 (길이 초과)")

        return True

    except Exception as e:
        print(f"❌ Commit 메시지 생성 실패: {e}")
        return False


def generate_pr_description(safe_diff, model, temperature, max_tokens):
    """Pull Request 설명을 생성한다."""
    print_step(1, "Pull Request 설명 생성")

    try:
        pr_prompt = create_pr_prompt(safe_diff)

        pr_description = generate_text(
            pr_prompt,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature
        )

        print("✓ PR 설명 생성 완료")
        print_header("생성된 PR 설명")
        print(pr_description)
        print_separator()

        # PR 제목 추출
        pr_lines = [
            line.strip()
            for line in pr_description.strip().splitlines()
            if line.strip()
        ]

        if not pr_lines:
            print("✗ PR 제목이 없습니다.")
            return False

        pr_title = pr_lines[0]

        if pr_title.startswith("# "):
            pr_title = pr_title[2:].strip()

        # 검증
        title_valid = validate_pr_title(pr_title)
        description_valid = validate_pr_description(pr_description)

        print(f"✓ PR 제목 검증: {'통과' if title_valid else '실패 (길이 초과)'}")
        print(f"✓ PR 설명 검증: {'통과' if description_valid else '실패 (필수 항목 미흡)'}")

        return title_valid and description_valid

    except Exception as e:
        print(f"❌ PR 설명 생성 실패: {e}")
        return False


def main():
    """프로그램의 전체 실행 흐름을 관리한다."""

    # 명령행 인자 파싱
    parser = argparse.ArgumentParser(
        description="AI를 활용한 Git Commit 메시지 및 PR 설명 자동 생성 도구"
    )

    parser.add_argument(
        "command",
        choices=["commit", "pr", "all"],
        default="all",
        nargs="?",
        help="생성할 항목: commit(커밋만), pr(PR만), all(모두)"
    )

    parser.add_argument(
        "-model",
        default="claude-sonnet-4",
        help="사용할 AI 모델 (기본값: claude-sonnet-4)"
    )

    parser.add_argument(
        "-temperature",
        type=float,
        default=0.2,
        help="모델의 창의성 수준, 0.0~1.0 (기본값: 0.2)"
    )

    parser.add_argument(
        "-max-tokens",
        type=int,
        default=2000,
        help="최대 생성 토큰 수 (기본값: 2000)"
    )

    args = parser.parse_args()

    # API 호출 횟수 초기화
    reset_api_call_count()

    print("\n" + "=" * 70)
    print("🚀 AI Commit Message & PR Description Generator")
    print("=" * 70)

    print(f"\n📋 설정:")
    print(f"  - 명령어: {args.command.upper()}")
    print(f"  - 모델: {args.model}")
    print(f"  - Temperature: {args.temperature}")
    print(f"  - Max Tokens: {args.max_tokens}")

    # 1. Git 변경 내용 수집
    print_step(0, "Git 변경 내용 수집")

    try:
        changes = get_git_changes()

        if not changes:
            print("❌ Git 변경 사항이 없습니다.")
            return

        print("✓ Git 변경 내용 수집 성공")
        print(f"  - Status: {len(changes['status'])} bytes")
        print(f"  - Diff: {len(changes['diff'])} bytes")
        print(f"  - Untracked: {len(changes['untracked'])}개 파일")

    except Exception as e:
        print(f"❌ Git 변경 내용 수집 실패: {e}")
        return

    # 2. Git 변경 내용 통합 및 보안 처리
    print_step(0, "보안 처리")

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
    print_step(0, "AI API 전송 승인")

    if not confirm_safe_mode():
        print("⚠️  AI API 전송을 취소했습니다.")
        return

    print("✓ AI API 전송 승인")

    # 4. Commit 메시지 생성 (command가 'commit' 또는 'all'일 경우)
    commit_success = True
    if args.command in ["commit", "all"]:
        commit_success = generate_commit_message(
            safe_diff,
            args.model,
            args.temperature,
            args.max_tokens
        )
        if not commit_success and args.command == "commit":
            print("\n❌ Commit 메시지 생성에 실패했습니다.")
            print_api_stats()
            return

    # 5. Pull Request 설명 생성 (command가 'pr' 또는 'all'일 경우)
    pr_success = True
    if args.command in ["pr", "all"]:
        pr_success = generate_pr_description(
            safe_diff,
            args.model,
            args.temperature,
            args.max_tokens
        )
        if not pr_success and args.command == "pr":
            print("\n❌ PR 설명 생성에 실패했습니다.")
            print_api_stats()
            return

    # 6. 최종 결과
    print("\n" + "=" * 70)
    print("✅ 프로그램 실행 완료")
    print("=" * 70)

    print_api_stats()


def print_api_stats():
    """API 호출 통계를 출력한다."""
    api_calls = get_api_call_count()
    print(f"\n📊 API 호출 통계:")
    print(f"  - 총 API 호출 횟수: {api_calls}회")
    if api_calls > 0:
        print(f"  - 호출 상태: ✓ 완료")
    else:
        print(f"  - 호출 상태: ✗ 호출 없음")


if __name__ == "__main__":
    main()
