#!/bin/sh
# Runs what CI runs, so people and agents check a change the same way.
#   ./x plugins  every manifest, catalog entry, skill and link (scripts/plugins.py)
#   ./x test     the checker's tests and each skill's own tests
#   ./x check    both
set -eu
cd "$(dirname "$0")"

run_plugins() {
  python3 scripts/plugins.py check
}

run_test() {
  (cd scripts && python3 -m unittest discover -q -p 'test_*.py')
  for file in */skills/*/tests/*.test.mjs; do
    [ -e "$file" ] || continue
    node --experimental-strip-types --disable-warning=ExperimentalWarning --test "$file"
  done
  for folder in */skills/*/tests; do
    ls "$folder"/test_*.py >/dev/null 2>&1 || continue
    (cd "$folder" && python3 -m unittest discover -q -p 'test_*.py')
  done
}

case ${1:-help} in
  plugins) run_plugins ;;
  test) run_test ;;
  check) run_plugins; run_test ;;
  *) sed -n '2,5p' "$0" | sed 's/^# \{0,1\}//'; exit 1 ;;
esac
