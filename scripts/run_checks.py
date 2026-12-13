import os
import re
import shlex
import subprocess
import sys
from pathlib import Path


CHECKS = (
    (
        "Black",
        (
            "black",
            "--check",
            "--diff",
            "src",
            "tests",
            "scripts",
            "vulture_whitelist.py",
        ),
    ),
    ("Flake8", ("flake8", "src", "--extend-ignore=CCR001")),
    (
        "Cognitive complexity",
        ("flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"),
    ),
    ("Pyrefly", ("pyrefly", "check", "--config", "pyrefly.toml")),
    ("Vulture", ("vulture", "src", "vulture_whitelist.py")),
    ("Bandit", ("bandit", "-r", "src")),
    ("Pytest", ("pytest", "-q")),
)


def main() -> int:
    report = Path("static-analysis.md")
    report.write_text("# Static analysis and tests\n", encoding="utf-8")
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1"}
    for title, arguments in CHECKS:
        command = (sys.executable, "-m", *arguments)
        print(f"\n--- {title}: {shlex.join(command)} ---", flush=True)
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
        )
        print(result.stdout, end="", flush=True)
        longest = max(map(len, re.findall(r"`+", result.stdout)), default=0)
        fence = "`" * max(3, longest + 1)
        with report.open("a", encoding="utf-8") as file:
            file.write(
                f"\n## {title}\n\n"
                f"Command: `{shlex.join(('python', '-m', *arguments))}`\n\n"
                f"Exit code: **{result.returncode}**\n\n"
                f"{fence}text\n{result.stdout.rstrip() or '(no output)'}\n{fence}\n"
            )
        if result.returncode:
            break

    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(summary).open("a", encoding="utf-8") as file:
            file.write(report.read_text(encoding="utf-8"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
