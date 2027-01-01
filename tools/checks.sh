#!/bin/bash
# GitHub's result for the site: the newest publishing of GitHub Pages (our own workflows are off, rules/issues.md). Boaz doesn't read GitHub's mails; the QA looks here.
#   bash tools/checks.sh           after every push to main, about 5 minutes later; exit 1: one has failed; exit 3: GitHub shows no result yet for the newest main: look again
# The log of a failed one: gh api repos/boaznahum/cubes-solutions/actions/runs/ID/jobs --jq '.jobs[].steps[] | select(.conclusion=="failure").name'
R=repos/boaznahum/cubes-solutions; bad=0
show='[.workflow_runs[] | select(.conclusion != "cancelled")][0] | select(. != null) | "\(.conclusion // "running")  \(.created_at)  \(.head_sha[:8])  run \(.id)"'
main=$(gh api "$R/commits/main" --jq .sha) || exit 2
while IFS='|' read -r id name; do
  line=$(gh api "$R/actions/workflows/$id/runs?head_sha=$main&per_page=10" --jq "$show") || exit 2      # the run of this very commit: GitHub's list of all runs can be hours old (the Polaris QA, 2027-01-01)
  if [ -z "$line" ]; then bad=3; echo "NO RESULT YET for main ${main:0:8}. The newest that GitHub lists, perhaps an old one:"; line=$(gh api "$R/actions/workflows/$id/runs?branch=main&per_page=10" --jq "$show") || exit 2; fi
  echo "$name: ${line:-never ran on main}"
  case "$line" in failure*|timed_out*|startup_failure*) bad=1 ;; esac
done < <(gh api "$R/actions/workflows?per_page=100" --jq '.workflows[] | select(.state == "active" and (.path | startswith("dynamic/"))) | "\(.id)|\(.name)"')
exit $bad
