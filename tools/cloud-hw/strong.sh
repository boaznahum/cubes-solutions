#!/bin/bash
# One test of a stronger card, NVIDIA RTX PRO 6000, beside the reserve (#143). After setup.sh, in Google Cloud Shell:
#
#     bash strong.sh        # makes the machine "strong", waits for Claude's test, takes it away again by itself
#     bash strong.sh off    # takes it away now, if the window was closed before the end
#
# The gate sends the orders to "strong" while it exists, and to the reserve's own card before and after: the same address and secret.
# At most 25 minutes of waiting, about $3.19 an hour. Forgotten: idle it switches off by itself (none when idle), and costs nothing.
set -euo pipefail
regions=(europe-west4 europe-west1 us-central1)      # the first one that gives this card
say() { printf '\n\033[1m%s\033[0m\n' "$*"; }
stop() { printf '\n\033[1mSTOPPED: %s\033[0m\n' "$*"; exit 1; }
again() { local n; for n in {1..12}; do "$@" && return; echo "(Google doesn't know it yet: once more in 10 seconds)" >&2; sleep 10; done; return 1; }
[ $# = 0 ] || [ "$*" = off ] || stop "write strong.sh, or strong.sh off"

project=$(gcloud projects list --filter='labels.purpose=cube-cloud-hw AND lifecycleState=ACTIVE' --format='value(projectId)')
[ -n "$project" ] && [ "$(wc -l <<< "$project")" = 1 ] || stop "the reserve is not there: setup.sh makes it"
export CLOUDSDK_CORE_PROJECT=$project CLOUDSDK_CORE_DISABLE_PROMPTS=1
where() { gcloud run services list --filter="metadata.name=$1" --format='value(region)'; }
home=$(where gate); own=$(where card)
[ -n "$home" ] && [ -n "$own" ] || stop "the reserve is not complete: setup.sh makes it"
card=$(gcloud run services describe card --region="$own" --format='value(status.url)')
[ -n "$card" ] || stop "Google doesn't say the address of the reserve's card. Nothing was changed"

off() {
  trap '' INT TERM HUP; trap - EXIT; set +e
  local r bad=0
  say "Taking the strong card away"
  again gcloud run services update gate --region="$home" --update-env-vars="GPU_URL=$card" --format=none || bad=1
  for r in $(where strong); do again gcloud run services delete strong --region="$r" || bad=1; done
  [ -z "$(where strong)" ] || bad=1
  [ $bad = 0 ] || stop "not everything went away. Idle it costs nothing. Run the same line again with \"off\" at its end"
  say "The strong card is gone. The reserve is as it was."
}
if [ "${1:-}" = off ]; then off; exit; fi

say "This makes ONE test of a stronger card (NVIDIA RTX PRO 6000):"
echo "- about 3.20 dollars an hour while it is on. The whole test: about 0.60 dollars, at most about 1.60"
echo "- it goes away by itself after the test, or after 25 minutes. Leave this window open"
answer=; while [ -z "${answer//[[:space:]]/}" ]; do read -rp 'Type yes to make it: ' answer || break; done      # an empty Enter, for example from pasting, only asks again
[[ ${answer,,} =~ ^[[:space:]]*yes[[:space:]]*$ ]] || stop "nothing was made"

trap off EXIT; trap 'exit 1' INT TERM HUP
say "1 of 3: the machine (some minutes)"
image=$(gcloud run services describe card --region="$own" --format='value(spec.template.spec.containers[0].image)')
who() { echo "cube-$1@$project.iam.gserviceaccount.com"; }
region=
for r in "${regions[@]}"; do
  if gcloud run deploy strong --image="$image" --region="$r" --service-account="$(who card)" --no-allow-unauthenticated \
    --gpu=1 --gpu-type=nvidia-rtx-pro-6000 --no-gpu-zonal-redundancy --cpu=20 --memory=80Gi --no-cpu-throttling --max=1 --max-instances=1 --min-instances=0 \
    --concurrency=1 --timeout=1200 --set-env-vars=CUBE_GPU=1,LIMIT=900; then region=$r; break; fi
  echo "(not in $r)"
  gcloud run services delete strong --region="$r" 2>/dev/null || true
done
[ -n "$region" ] || stop "Google gave no such card in ${regions[*]}. Send Claude the red lines above"

say "2 of 3: the gate"
again gcloud run services add-iam-policy-binding strong --region="$region" --member="serviceAccount:$(who gate)" --role=roles/run.invoker --format=none
strong=$(gcloud run services describe strong --region="$region" --format='value(status.url)')
[ -n "$strong" ] || stop "Google doesn't say the address of the strong card"
begin=$(date -u +%Y-%m-%dT%H:%M:%SZ)
gcloud run services update gate --region="$home" --update-env-vars="GPU_URL=$strong" --format=none

say "3 of 3: READY ($region). Write this to Claude, in the chat \"Cloud hardware (reserve)\":"
echo "The strong card is ready. Start the test, at most 1.60 dollars."
echo
echo "Leave this window open. It waits for the test and then takes the card away."
SECONDS=0
for n in {1..150}; do          # an order that was answered to its end is in Google's log of requests
  [ $SECONDS -lt 1500 ] || break
  sleep 10
  if [ -n "$(gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=strong AND httpRequest.requestMethod=POST AND httpRequest.status=200 AND timestamp>=\"$begin\"" \
    --limit=1 --format='value(insertId)' 2>/dev/null)" ]; then say "The test is done."; exit 0; fi
done
say "No test came in 25 minutes."
