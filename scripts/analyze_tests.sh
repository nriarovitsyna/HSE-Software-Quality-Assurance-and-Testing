#!/usr/bin/env bash
# Анализ tests/: находки ожидаемы и разобраны в отчёте, поэтому это не шаг CI.
mkdir -p reports/tests-analysis

run() {
  local out="reports/tests-analysis/$1"
  shift
  echo "==> $*"
  "$@" > "$out" 2>&1
  echo "exit code: $?" >> "$out"
}

run vulture_tests.txt  vulture tests
run bandit_tests.txt   bandit -r tests
run bandit_tests_skip_b101_b105.txt bandit -r tests -s B101,B105