#!/bin/bash
# Sets up the reserve in Google Cloud, all of it (#143). Boaz runs it in Google Cloud Shell: FOR-BOAZ.md. Run it again after a stop:
# it goes on, and changes nothing that is there already. remove.sh takes everything away.
#
# Makes a project of its own with: the program (an image), the machine with the card (Cloud Run, NVIDIA L4, private), the gate (no card,
# asks for the secret), the secret, and a budget alarm. Limits: one machine at most, none when idle, 20 minutes for one order.
set -euo pipefail
cd "$(dirname "$0")"
regions=(europe-west1 europe-west4 us-central1)      # the first one that gives a card
budget=20                                            # a month, in the money of the billing account: only an alarm, by e-mail

say() { printf '\n\033[1m%s\033[0m\n' "$*"; }
stop() { printf '\n\033[1mSTOPPED: %s\033[0m\n' "$*"; exit 1; }
again() { local n; for n in {1..30}; do "$@" && return; echo "(Google doesn't know it yet: once more in 10 seconds)" >&2; sleep 10; done; return 1; }      # new things need some minutes

billing=$(gcloud billing accounts list --filter=open=true --format='value(name.basename(),displayName)') || stop "are you signed in?"
[ -n "$billing" ] || stop "this Google account has no active billing account"
if [ "$(wc -l <<< "$billing")" -gt 1 ]; then
  say "Which billing account? Type its number:"
  mapfile -t rows <<< "$billing"; select row in "${rows[@]}"; do [ -n "$row" ] && break; done
  billing=$row
fi
account=${billing%%[[:space:]]*}
money=$(gcloud billing accounts describe "$account" --format='value(currencyCode)')
project=$(gcloud projects list --filter='labels.purpose=cube-cloud-hw AND lifecycleState=ACTIVE' --format='value(projectId)' | head -1)

say "This makes the reserve for drawing cube pictures:"
echo "- a new project of its own, paid by the billing account \"$(cut -f2 <<< "$billing")\"${project:+ (it is there already: $project)}"
echo "- one machine with a graphics card at most. Idle: off. Working: about 1 dollar an hour"
echo "- storing the program: about 1 cent a month"
echo "- an e-mail when a month costs more than half of $budget ${money:-}, and at $budget. It warns, it doesn't switch off"
answer=; while [ -z "${answer//[[:space:]]/}" ]; do read -rp 'Type yes to make it: ' answer || break; done      # an empty Enter, for example from pasting, only asks again
[[ ${answer,,} =~ ^[[:space:]]*yes[[:space:]]*$ ]] || stop "nothing was made"

say "1 of 5: the project"
if [ -z "$project" ]; then
  project=cube-cloud-hw-$(openssl rand -hex 4)
  gcloud projects create "$project" --name="Cube cloud hardware" --labels=purpose=cube-cloud-hw
fi
export CLOUDSDK_CORE_PROJECT=$project CLOUDSDK_CORE_DISABLE_PROMPTS=1
again gcloud billing projects link "$project" --billing-account="$account" --format=none
again gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com secretmanager.googleapis.com \
  billingbudgets.googleapis.com iam.googleapis.com

say "2 of 5: the budget alarm"
if [ -z "$(again gcloud billing budgets list --billing-account="$account" --filter="displayName=$project" --format='value(name)')" ]; then
  again gcloud billing budgets create --billing-account="$account" --display-name="$project" --filter-projects="projects/$project" \
    --budget-amount="$budget" --threshold-rule=percent=0.5 --threshold-rule=percent=1.0 --format=none || stop "no budget alarm, so no machine either"
fi

say "3 of 5: the secret"
who() { echo "cube-$1@$project.iam.gserviceaccount.com"; }      # Google wants 6 to 30 letters before the @
for name in builder card gate; do                    # card: the machine that runs the drawing scripts; it may do nothing in Google
  gcloud iam service-accounts describe "$(who $name)" >/dev/null 2>&1 || gcloud iam service-accounts create "cube-$name"
done
again gcloud projects add-iam-policy-binding "$project" --member="serviceAccount:$(who builder)" --role=roles/cloudbuild.builds.builder --condition=None --format=none
gcloud secrets describe gate-key >/dev/null 2>&1 || gcloud secrets create gate-key --replication-policy=automatic
[ -n "$(gcloud secrets versions list gate-key --filter=state=enabled --format='value(name)')" ] ||
  openssl rand -hex 32 | tr -d '\n' | gcloud secrets versions add gate-key --data-file=-
again gcloud secrets add-iam-policy-binding gate-key --member="serviceAccount:$(who gate)" --role=roles/secretmanager.secretAccessor --format=none

say "4 of 5: the program (about 5 minutes)"
image=${regions[0]}-docker.pkg.dev/$project/cloud-hw/draw:1
gcloud artifacts repositories describe cloud-hw --location="${regions[0]}" >/dev/null 2>&1 ||
  gcloud artifacts repositories create cloud-hw --repository-format=docker --location="${regions[0]}"
build() { gcloud builds submit . --config=build.yaml --substitutions="_IMAGE=$image" --service-account="projects/$project/serviceAccounts/$(who builder)"; }
build || { sleep 60; build; } || stop "the program could not be built"      # at most twice: a build that fails must not run for hours

say "5 of 5: the machine with the card, and the gate"
region=
for r in "${regions[@]}"; do
  if gcloud run deploy card --image="$image" --region="$r" --service-account="$(who card)" --no-allow-unauthenticated \
    --gpu=1 --gpu-type=nvidia-l4 --no-gpu-zonal-redundancy --cpu=4 --memory=16Gi --no-cpu-throttling --max=1 --max-instances=1 --min-instances=0 \
    --concurrency=1 --timeout=1200 --set-env-vars=CUBE_GPU=1,LIMIT=900; then region=$r; break; fi
  gcloud run services delete card --region="$r" 2>/dev/null || true
done
[ -n "$region" ] || stop "Google gave no graphics card. Send Claude the red lines above: probably the quota must be asked for"
again gcloud run services add-iam-policy-binding card --region="$region" --member="serviceAccount:$(who gate)" --role=roles/run.invoker --format=none
card=$(gcloud run services describe card --region="$region" --format='value(status.url)')
gcloud run deploy gate --image="$image" --region="$region" --service-account="$(who gate)" --allow-unauthenticated --command=python3 --args=/app/gate.py \
  --cpu=1 --memory=512Mi --max=1 --max-instances=1 --min-instances=0 --concurrency=20 --timeout=1260 --set-env-vars="GPU_URL=$card" --set-secrets=GATE_KEY=gate-key:latest
gate=$(gcloud run services describe gate --region="$region" --format='value(status.url)')

say "READY. Two things for Claude:"
echo "ADDRESS (send it in the chat):                                 ${gate#https://}"
echo "SECRET (only in Claude's secure form, never in a chat):        $(gcloud secrets versions access latest --secret=gate-key)"
