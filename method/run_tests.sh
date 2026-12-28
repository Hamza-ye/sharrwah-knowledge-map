#!/bin/sh
# The full test suite, run on HEAD in a separate worktree (reports/method-assessment.md, mechanism 8). A test that
# edits files in place (method/test_domain_mutations.py) then never touches the working tree. Exits 1 if any fails.
# RUN_MUTATIONS=0 skips the mutation test (the pre-push hook sets it when what that test checks is unchanged).
root=$(git rev-parse --show-toplevel) || exit 1
# Git sets these for a hook; the tests call git on the evidence repositories, which they would redirect here.
unset GIT_DIR GIT_INDEX_FILE GIT_WORK_TREE GIT_PREFIX GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_QUARANTINE_PATH
tmp=$(mktemp -d)
tested=$(git -C "$root" rev-parse --short HEAD)   # the commit tested, fixed before HEAD can move
git -C "$root" worktree add -q --detach "$tmp/tree" "$tested" || exit 1
# Built files git ignores (the access layer's extracts and lookup index, built from the evidence by sh_access.py)
# are linked from this tree, so the tests that read them find them.
for f in studies/class-model/access/extract studies/class-model/access/lookup.sqlite; do
  [ -e "$root/$f" ] && [ ! -e "$tmp/tree/$f" ] && ln -s "$root/$f" "$tmp/tree/$f"
done
# The tests only read the tree, so they run four at a time (TEST_JOBS changes that). The mutation test edits it, so it
# runs alone, after them. Each leaves its exit code in a file, and a test with none has failed.
one='n=$(basename "$1" .py); python3 -I "$1" > "$0/$n.out" 2>&1; echo $? > "$0/$n.code"'
ls "$tmp"/tree/method/test_*.py | grep -v /test_domain_mutations.py | xargs -P "${TEST_JOBS:-4}" -I{} sh -c "$one" "$tmp" {}
if [ "${RUN_MUTATIONS:-1}" = 0 ]; then echo "run_tests: test_domain_mutations skipped: what it tests is unchanged" >&2
else sh -c "$one" "$tmp" "$tmp/tree/method/test_domain_mutations.py"; fi
fail=0
for t in "$tmp"/tree/method/test_*.py; do
  n=$(basename "$t" .py)
  if [ "$n" = test_domain_mutations ] && [ "${RUN_MUTATIONS:-1}" = 0 ]; then continue; fi
  [ "$(cat "$tmp/$n.code" 2>/dev/null)" = 0 ] || { echo "run_tests: $n failed: $tmp/$n.out" >&2; fail=1; }
done
git -C "$root" worktree remove --force "$tmp/tree"
[ $fail = 0 ] && echo "run_tests: every test passes on $tested"
exit $fail
