
import subprocess


def run_git_command(command):
    """Git 명령어를 실행하고 결과를 반환한다."""
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())

    return result.stdout.strip()


def get_git_status():
    """Git 저장소의 변경 상태를 가져온다."""
    return run_git_command(["git", "status", "--short"])


def get_git_diff():
    """커밋되지 않은 변경 내용을 가져온다."""
    return run_git_command(["git", "diff", "HEAD"])


def get_git_changes():
    """변경 파일과 변경 내용을 하나로 수집한다."""
    status = get_git_status()
    diff = get_git_diff()

    if not status and not diff:
        return None

    return {
        "status": status,
        "diff": diff
    }
