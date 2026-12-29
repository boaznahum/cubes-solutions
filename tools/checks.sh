#!/bin/bash
# GitHub's result for the site: the newest publishing of GitHub Pages (our own workflows are off, rules/issues.md). Boaz doesn't read GitHub's mails; the QA looks here.
#   bash tools/checks.sh           after every push to main, about 5 minutes later; exit 1: one has failed
# The log of a failed one: gh api repos/boaznahum/cubes-solutions/actions/runs/ID/jobs --jq '.jobs[].steps[] | select(.conclusion=="failure").name'
R=repos/boaznahum/cubes-solutions/actions; bad=0
while IFS='|' read -r id name; do
  line=$(gh api "$R/workflows/$id/runs?branch=main&per_page=10" --jq '[.workflow_runs[] | select(.conclusion != "cancelled")][0] | select(. != null) | "\(.conclusion // "running")  \(.created_at)  \(.head_sha[:8])  run \(.id)"') || exit 2
  echo "$name: ${line:-never ran on main}"
  case "$line" in failure*|timed_out*|startup_failure*) bad=1 ;; esac
done < <(gh api "$R/workflows?per_page=100" --jq '.workflows[] | select(.state == "active" and (.path | startswith("dynamic/"))) | "\(.id)|\(.name)"')
exit $bad
