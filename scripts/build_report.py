"""Собирает markdown-отчёт (фактическая часть) из выводов проверок."""

import os
from pathlib import Path

REPORT_DIR = Path("reports/ci")

STEPS = [
    ("black", "01_black.txt", "black --check --diff src", "OUTCOME_BLACK"),
    ("flake8", "02_flake8.txt", "flake8 src --extend-ignore=CCR001", "OUTCOME_FLAKE8"),
    (
        "flake8-cognitive-complexity",
        "03_cognitive.txt",
        "flake8 src --select=CCR001 --max-cognitive-complexity=7",
        "OUTCOME_COGNITIVE",
    ),
    ("pyrefly", "04_pyrefly.txt", "pyrefly check", "OUTCOME_PYREFLY"),
    (
        "vulture",
        "05_vulture.txt",
        "vulture src vulture_whitelist.py",
        "OUTCOME_VULTURE",
    ),
    ("bandit", "06_bandit.txt", "bandit -r src", "OUTCOME_BANDIT"),
    ("pytest", "07_pytest.txt", "python -m pytest -q", "OUTCOME_PYTEST"),
]

STATUS = {
    "success": "код возврата 0",
    "failure": "ошибка (код возврата не 0)",
    "skipped": "не выполнялся (предыдущий шаг упал)",
    "cancelled": "отменён",
}


def read_output(name: str) -> str:
    path = REPORT_DIR / name
    if not path.exists():
        return "(вывода нет)"
    text = path.read_text(encoding="utf-8", errors="replace").rstrip()
    return text if text else "(пустой вывод: замечаний нет)"


def main() -> None:
    lines = ["# Отчёт статического анализа (фактическая часть)", ""]
    sha = os.environ.get("GITHUB_SHA", "")[:7]
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    if sha:
        lines.append(f"Коммит: `{sha}`, репозиторий: `{repo}`")
        lines.append("")

    outcomes = [os.environ.get(env, "skipped") for *_, env in STEPS]
    lines += ["| № | Проверка | Результат |", "|---|---|---|"]
    for number, ((title, _, _, _), outcome) in enumerate(zip(STEPS, outcomes), 1):
        lines.append(f"| {number} | {title} | {STATUS.get(outcome, outcome)} |")
    lines.append("")
    all_ok = all(outcome == "success" for outcome in outcomes)
    lines.append("**Итог: все проверки пройдены.**" if all_ok else "**Итог: есть ошибки.**")
    lines.append("")

    for number, ((title, filename, command, _), outcome) in enumerate(
        zip(STEPS, outcomes), 1
    ):
        lines += [
            f"## {number}. {title}",
            "",
            f"Команда: `{command}`",
            "",
            f"Результат: {STATUS.get(outcome, outcome)}",
            "",
            "```text",
            read_output(filename),
            "```",
            "",
        ]

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "report.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()