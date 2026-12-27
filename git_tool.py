import subprocess

def run_git(*args):
    result = subprocess.run(
        ["git", *args],
        capture_output=True, text=True, encoding="utf-8",
    )
    if result.returncode != 0:
        raise RuntimeError(f"Git 오류: {result.stderr.strip()}")
    return result.stdout

def get_status():
    return run_git("status", "--porcelain")

def get_diff():
    return run_git("diff", "HEAD")

def get_branch():
    first_line = run_git("status", "--porcelain", "--branch").splitlines()[0]
    return first_line.removeprefix("## ").split("...")[0]

def get_branch_diff(base="main"):
    return run_git("diff", "--merge-base", base)

if __name__ == "__main__":
    print(get_status())
    print(get_diff())