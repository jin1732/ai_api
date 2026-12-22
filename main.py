
"""
AI Commit Message & PR Description Generator
메인 실행 파일
"""

from git_utils import get_git_changes


def main():
    """프로그램의 전체 실행 흐름을 관리한다."""

    print("=" * 70)
    print("AI Commit Message & PR Description Generator")
    print("=" * 70)

    # 1. Git 변경 내용 수집
    print("\n[1단계] Git 변경 내용 수집")

    try:
        changes = get_git_changes()

        if not changes or not any(changes.values()):
            print("Git 변경 사항이 없습니다.")
            return

        print("✓ Git 변경 내용 수집 성공")

        print(f"- Status: {len(changes['status'])} bytes")
        print(f"- Diff: {len(changes['diff'])} bytes")
        print(f"- Untracked: {len(changes['untracked'])}개 파일")

    except Exception as e:
        print(f"Git 변경 내용 수집 실패: {e}")
        return


if __name__ == "__main__":
    main()
