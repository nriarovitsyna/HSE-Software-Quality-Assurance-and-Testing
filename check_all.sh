#!/usr/bin/env bash
# Полная цепочка проверок в порядке из задания.
# Каждый шаг пишет вывод в reports/after/ и останавливает скрипт при ошибке.
set -o pipefail
mkdir -p reports/after

run() {
  local out="reports/after/$1"
  shift
  echo "==> $*"
  "$@" 2>&1 | tee "$out"
  local rc=${PIPESTATUS[0]}
  echo "exit code: $rc" | tee -a "$out"
  return "$rc"
}

run 01_black.txt     black --check --diff src                                || exit 1
run 02_flake8.txt    flake8 src --extend-ignore=CCR001                       || exit 1
run 03_cognitive.txt flake8 src --select=CCR001 --max-cognitive-complexity=7 || exit 1
run 04_pyrefly.txt   pyrefly check                                           || exit 1
run 05_vulture.txt   vulture src vulture_whitelist.py                        || exit 1
run 06_bandit.txt    bandit -r src                                           || exit 1
run 00_pytest.txt    python -m pytest -q                                     || exit 1

echo "ALL CHECKS PASSED"