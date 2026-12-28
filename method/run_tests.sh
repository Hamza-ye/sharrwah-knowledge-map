#!/bin/sh
# The full test suite, run on HEAD in a separate worktree (reports/method-assessment.md, mechanism 8). A test that
# edits files in place (method/test_domain_mutations.py) then never touches the working tree. Exits 1 if any fails.
# RUN_MUTATIONS=0 skips the mutation test (the pre-push hook sets it when what that test checks is unchanged).
root=$(git rev-parse --show-toplevel) || exit 1
# Git sets these for a hook; the tests call git on the evidence repositories, which they would redirect here.
unset GIT_DIR GIT_INDEX_FILE GIT_WORK_TREE GIT_PREFIX GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_QUARANTINE_PATH
tmp=$(mktemp -d)
git -C "$root" worktree add -q --detach "$tmp/tree" HEAD || exit 1
fail=0
for t in "$tmp"/tree/method/test_*.py; do
  n=$(basename "$t" .py)
  if [ "$n" = test_domain_mutations ] && [ "${RUN_MUTATIONS:-1}" = 0 ]; then echo "run_tests: $n skipped: what it tests is unchanged" >&2; continue; fi
  python3 -I "$t" > "$tmp/$n.out" 2>&1 || { echo "run_tests: $n failed: $tmp/$n.out" >&2; fail=1; }
done
git -C "$root" worktree remove --force "$tmp/tree"
[ $fail = 0 ] && echo "run_tests: every test passes on $(git -C "$root" rev-parse --short HEAD)"
exit $fail
