# Static analysis and tests ? local run

Windows, Python 3.12.10, Java 24.0.1. Local paths are redacted.

## Black

Command: `python -m black --check --diff src tests scripts vulture_whitelist.py`

Exit code: **0**

```text
All done! ✨ 🍰 ✨
18 files would be left unchanged.
```

## Flake8

Command: `python -m flake8 src --extend-ignore=CCR001`

Exit code: **0**

```text
(no output)
```

## Cognitive complexity

Command: `python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Exit code: **0**

```text
(no output)
```

## Pyrefly

Command: `python -m pyrefly check --config pyrefly.toml`

Exit code: **0**

```text
 WARN PYTHONPATH environment variable is set to `<project>\.deps`. Checks in other environments may not include these paths.
 INFO Checking project configured at `<project>\pyrefly.toml`
 WARN PYTHONPATH environment variable is set to `<project>\.deps`. Checks in other environments may not include these paths.
 INFO 0 errors
```

## Vulture

Command: `python -m vulture src vulture_whitelist.py`

Exit code: **0**

```text
(no output)
```

## Bandit

Command: `python -m bandit -r src`

Exit code: **0**

```text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-13 14:05:17.345879

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 500
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 1

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
```

## Pytest

Command: `python -m pytest -q`

Exit code: **0**

```text
.......................................................................  [100%]
71 passed in 9.12s
```
