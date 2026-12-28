#!/bin/bash
# A new secret for the gate, and the old one is worth nothing any more (#143): for when the old one was seen somewhere. In Google Cloud
# Shell, after setup.sh:    bash secret.sh
# Free. The address stays. Until the new secret is saved in Claude's secure form, Claude can't order pictures.
set -euo pipefail
say() { printf '\n\033[1m%s\033[0m\n' "$*"; }
stop() { printf '\n\033[1mSTOPPED: %s\033[0m\n' "$*"; exit 1; }

project=$(gcloud projects list --filter='labels.purpose=cube-cloud-hw AND lifecycleState=ACTIVE' --format='value(projectId)')
[ -n "$project" ] && [ "$(wc -l <<< "$project")" = 1 ] || stop "the reserve is not there: setup.sh makes it"
export CLOUDSDK_CORE_PROJECT=$project CLOUDSDK_CORE_DISABLE_PROMPTS=1
home=$(gcloud run services list --filter="metadata.name=gate" --format='value(region)')
[ -n "$home" ] || stop "there is no gate: setup.sh makes it"
gate=$(gcloud run services describe gate --region="$home" --format='value(status.url)')

say "This makes a new secret for the gate. The old one stops working at once. It costs nothing."
answer=; while [ -z "${answer//[[:space:]]/}" ]; do read -rp 'Type yes to make it: ' answer || break; done      # an empty Enter, for example from pasting, only asks again
[[ ${answer,,} =~ ^[[:space:]]*yes[[:space:]]*$ ]] || stop "nothing was changed"

says() { printf 'X-Cloud-Hw-Key: %s\n' "$1" | curl -s -o /dev/null -w '%{http_code}' --max-time 30 -H @- "$gate/" || true; }      # 200: open; 403: refused. Doesn't start the card
old=$(gcloud secrets versions access latest --secret=gate-key)
before=$(gcloud secrets versions list gate-key --filter='state!=destroyed' --format='value(name.basename())')
new=$(openssl rand -hex 32)
version=$(printf %s "$new" | gcloud secrets versions add gate-key --data-file=- --format='value(name.basename())')
[ -n "$version" ] || stop "Google didn't take the new secret. The old one still works"
gcloud run services update gate --region="$home" --update-secrets="GATE_KEY=gate-key:$version" --format=none      # the number, not "latest": so the gate starts anew

for n in {1..12}; do
  [ "$(says "$new")" = 200 ] && [ "$(says "$old")" = 403 ] && break
  [ "$n" -lt 12 ] || stop "the gate doesn't take the new secret yet. Run the same line again"
  sleep 5
done
for v in $before; do gcloud secrets versions destroy "$v" --secret=gate-key --format=none; done

say "READY. The old secret is refused, the new one works."
echo "NEW SECRET (only in Claude's secure form, never in a chat):    $new"
