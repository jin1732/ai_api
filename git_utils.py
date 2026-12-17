
import subprocess
import os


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

def get_untracked_files():
    """Git이 아직 추적하지 않는 신규 파일의 내용을 가져온다."""
    files = run_git_command(["git", "ls-files", "--others", "--exclude-standard"])

    untracked_changes = []

    if not files:
        return untracked_changes

    for file_path in files.splitlines():
        if os.path.isfile(file_path):
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            untracked_changes.append({
                "file": file_path,
                "content": content
            })

    return untracked_changes

def get_git_changes():
    """변경 파일과 내용을 하나로 수집한다."""
    status = get_git_status()
    diff = get_git_diff()
    untracked = get_untracked_files()

    if not status and not diff and not untracked:
        return None

    return {
        "status": status,
        "diff": diff,
        "untracked": untracked
    }
