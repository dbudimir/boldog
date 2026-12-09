#!/usr/bin/env bash
# fixture-reset — restore the shared mock-storefront fixture to its
# committed state before an experiment run.
#
# The budi-orc scenario suite's fixture accumulates edits across
# runs by design; experiment 1 requires every run to start from the
# same baseline (docs/experiment-1-plan.md §4). This restores
# tracked files under the fixture path and removes untracked ones.
# It touches nothing outside the fixture directory.
#
#   BOLDOG_FIXTURE=/path/to/mock-project tools/experiment/fixture-reset.sh
set -euo pipefail

FIXTURE="${BOLDOG_FIXTURE:-$HOME/workspace/dev/budi-orc/tools/scenario-runner/mock-project}"
if [ ! -d "$FIXTURE" ]; then
  echo "error: fixture not found at $FIXTURE" >&2
  exit 1
fi
REPO="$(git -C "$FIXTURE" rev-parse --show-toplevel)"
git -C "$REPO" checkout -- "$FIXTURE"
git -C "$REPO" clean -fd "$FIXTURE" >/dev/null
LEFT="$(git -C "$REPO" status --porcelain -- "$FIXTURE" | wc -l | tr -d ' ')"
echo "fixture reset: $FIXTURE (repo $REPO, $LEFT paths still dirty)"
[ "$LEFT" = "0" ]
