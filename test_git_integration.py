"""
Git Integration 테스트 파일
git_utils.py의 모든 함수를 테스트하고 결과를 출력한다.
"""

from git_utils import (
    run_git_command,
    get_git_status,
    get_git_diff,
    get_untracked_files,
    get_git_changes
)

print("=" * 70)
print("Git Integration 테스트")
print("=" * 70)
print()

# 1. Git Status 테스트
print("1️⃣  get_git_status() 테스트")
print("-" * 70)
try:
    status = get_git_status()
    print("✓ 성공")
    print(f"결과:\n{status if status else '(변경 사항 없음)'}")
except Exception as e:
    print(f"✗ 실패: {e}")
print()

# 2. Git Diff 테스트
print("2️⃣  get_git_diff() 테스트")
print("-" * 70)
try:
    diff = get_git_diff()
    if diff:
        # 처음 500자만 출력
        print("✓ 성공")
        print(f"결과 (처음 500자):\n{diff[:500]}...")
    else:
        print("✓ 성공 (변경 사항 없음)")
except Exception as e:
    print(f"✗ 실패: {e}")
print()

# 3. Untracked Files 테스트
print("3️⃣  get_untracked_files() 테스트")
print("-" * 70)
try:
    untracked = get_untracked_files()
    print("✓ 성공")
    if untracked:
        print(f"미추적 파일 수: {len(untracked)}개")
        for file_info in untracked:
            print(f"  - {file_info['file']}")
            # 파일 내용 미리보기 (100자)
            content_preview = file_info['content'][:100].replace('\n', '\\n')
            print(f"    내용: {content_preview}...")
    else:
        print("미추적 파일 없음")
except Exception as e:
    print(f"✗ 실패: {e}")
print()

# 4. Git Changes 통합 테스트
print("4️⃣  get_git_changes() 테스트")
print("-" * 70)
try:
    changes = get_git_changes()
    print("✓ 성공")
    if changes:
        print(f"통합 결과:")
        print(f"  - status: {len(changes['status'])} bytes")
        print(f"  - diff: {len(changes['diff'])} bytes")
        print(f"  - untracked: {len(changes['untracked'])}개 파일")
    else:
        print("변경 사항 없음")
except Exception as e:
    print(f"✗ 실패: {e}")
print()

print("=" * 70)
print("테스트 완료!")
print("=" * 70)
