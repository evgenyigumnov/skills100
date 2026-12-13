from pathlib import Path
import subprocess


root = Path.cwd()
worktree = root / ".worktrees" / "isolated-demo"
branch = "experiments/isolation-demo"


def git(*args: str, cwd: Path = root) -> str:
    result = subprocess.run(
        ["git", *args], cwd=cwd, text=True, capture_output=True, check=True
    )
    return result.stdout.strip()


assert git("branch", "--show-current") == "main"
assert worktree.is_dir()
assert git("rev-parse", "--show-toplevel", cwd=worktree) == str(worktree)
assert git("branch", "--show-current", cwd=worktree) == branch
assert (worktree / "probe.txt").read_text() == "hello from isolated worktree"
assert not (root / "probe.txt").exists()
assert str(worktree) in git("worktree", "list", "--porcelain")
assert git("status", "--short") == ""
print("WORKTREE_PASS")
