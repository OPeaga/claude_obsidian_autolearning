import re
import subprocess

FALLBACK_BRANCH = "sem-branch"
SANITIZE_PATTERN = re.compile(r"[^A-Za-z0-9._-]")


def current_branch():
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return FALLBACK_BRANCH

    if result.returncode != 0:
        return FALLBACK_BRANCH

    branch = result.stdout.strip()
    if not branch:
        return FALLBACK_BRANCH

    return SANITIZE_PATTERN.sub("-", branch)


def session_file_name():
    return f"SESSION-{current_branch()}.md"
