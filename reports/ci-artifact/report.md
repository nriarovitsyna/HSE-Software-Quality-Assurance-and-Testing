# Отчёт статического анализа (фактическая часть)

Коммит: `ad36fb0`, репозиторий: `nriarovitsyna/HSE-Software-Quality-Assurance-and-Testing`

| № | Проверка | Результат |
|---|---|---|
| 1 | black | код возврата 0 |
| 2 | flake8 | код возврата 0 |
| 3 | flake8-cognitive-complexity | код возврата 0 |
| 4 | pyrefly | код возврата 0 |
| 5 | vulture | код возврата 0 |
| 6 | bandit | код возврата 0 |
| 7 | pytest | код возврата 0 |

**Итог: все проверки пройдены.**

## 1. black

Команда: `black --check --diff src`

Результат: код возврата 0

```text
All done! ✨ 🍰 ✨
11 files would be left unchanged.
```

## 2. flake8

Команда: `flake8 src --extend-ignore=CCR001`

Результат: код возврата 0

```text
(пустой вывод: замечаний нет)
```

## 3. flake8-cognitive-complexity

Команда: `flake8 src --select=CCR001 --max-cognitive-complexity=7`

Результат: код возврата 0

```text
(пустой вывод: замечаний нет)
```

## 4. pyrefly

Команда: `pyrefly check`

Результат: код возврата 0

```text
 INFO Checking project configured at `/home/runner/work/HSE-Software-Quality-Assurance-and-Testing/HSE-Software-Quality-Assurance-and-Testing/pyrefly.toml`
 INFO 0 errors
```

## 5. vulture

Команда: `vulture src vulture_whitelist.py`

Результат: код возврата 0

```text
(пустой вывод: замечаний нет)
```

## 6. bandit

Команда: `bandit -r src`

Результат: код возврата 0

```text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-10 18:28:45.822487+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 678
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

## 7. pytest

Команда: `python -m pytest -q`

Результат: код возврата 0

```text
.......................................................................  [100%]
71 passed in 0.68s
```
