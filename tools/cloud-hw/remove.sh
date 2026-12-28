#!/bin/bash
# Takes the whole reserve away: the budget alarm and the project with everything in it. In Google Cloud Shell, like setup.sh.
set -euo pipefail
project=$(gcloud projects list --filter='labels.purpose=cube-cloud-hw AND lifecycleState=ACTIVE' --format='value(projectId)')
[ -n "$project" ] || { echo "There is no reserve: nothing to remove."; exit 0; }
[ "$(wc -l <<< "$project")" = 1 ] || { echo "More than one project has the label cube-cloud-hw; nothing was removed:"; echo "$project"; exit 1; }
echo "This removes the project $project and everything in it. Your other projects stay as they are."
answer=; while [ -z "${answer//[[:space:]]/}" ]; do read -rp 'Type yes to remove it: ' answer || break; done      # an empty Enter, for example from pasting, only asks again
[[ ${answer,,} =~ ^[[:space:]]*yes[[:space:]]*$ ]] || { echo "Nothing was removed."; exit 1; }
export CLOUDSDK_CORE_DISABLE_PROMPTS=1
account=$(gcloud billing projects describe "$project" --format='value(billingAccountName.basename())')
if [ -n "$account" ]; then
  for b in $(gcloud billing budgets list --billing-account="$account" --billing-project="$project" --filter="displayName=$project" --format='value(name)'); do
    gcloud billing budgets delete "$b" --billing-project="$project"
  done
  gcloud billing projects unlink "$project" --format=none      # from this moment on it can't cost anything
fi
gcloud projects delete "$project"
echo "Removed. Google keeps a deleted project for 30 days, switched off, and then erases it."
