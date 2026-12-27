#!/bin/bash
# The second way, only if the card doesn't work in Cloud Run: a normal machine with the same card (g2-standard-4, NVIDIA L4) behind the
# same gate, with the same address and secret. After setup.sh, in Google Cloud Shell:
#
#     bash vm.sh 3          # makes it, for 3 hours; then Google deletes it by itself. It costs from now on, also when idle: about $0.75 an hour
#     bash vm.sh off        # deletes it now, and the gate goes back to Cloud Run
#
# NOT TRIED YET (2026-12-26). It needs the quota "GPUs (all regions)" of 1, which is 0 in a new project: Boaz asks Google for it once.
set -euo pipefail
hours=${1:-}
[[ $hours =~ ^([1-9]|1[0-2]|off)$ ]] || { sed -n '2,8p' "$0"; exit 2; }
project=$(gcloud projects list --filter='labels.purpose=cube-cloud-hw AND lifecycleState=ACTIVE' --format='value(projectId)')
[ -n "$project" ] && [ "$(wc -l <<< "$project")" = 1 ] || { echo "Run setup.sh first."; exit 1; }
export CLOUDSDK_CORE_PROJECT=$project CLOUDSDK_CORE_DISABLE_PROMPTS=1
region=$(gcloud run services list --filter=metadata.name=gate --format='value(region)'); zone=$region-b
[ -n "$region" ] || { echo "There is no gate: run setup.sh first."; exit 1; }
if [ "$hours" = off ]; then
  gcloud compute instances delete card --zone="$zone" || echo "(it was gone already)"
  gcloud run services update gate --region="$region" --clear-network \
    --update-env-vars="GPU_URL=$(gcloud run services describe card --region="$region" --format='value(status.url)')"
  exit
fi
answer=; while [ -z "${answer//[[:space:]]/}" ]; do read -rp "A machine for $hours hours, about $((hours * 3 / 4 + 1)) dollars. Type yes: " answer || break; done      # an empty Enter, for example from pasting, only asks again
[[ ${answer,,} =~ ^[[:space:]]*yes[[:space:]]*$ ]] || { echo "Nothing was made."; exit 1; }
gcloud services enable compute.googleapis.com
start=$(mktemp); trap 'rm -f "$start"' EXIT
cat > "$start" <<'X'
#!/bin/bash
set -e
export HOME=/root
apt-get update && apt-get install -y git python3-venv libx11-6 libxrender1 libxfixes3 libxi6 libxkbcommon0 libxext6 libsm6 libice6 libgl1 libegl1 libgomp1
python3 -m venv /opt/uv && /opt/uv/bin/pip install uv
/opt/uv/bin/uv venv --python 3.13 /opt/draw && /opt/uv/bin/uv pip install --python /opt/draw/bin/python bpy==5.3.1 numpy==2.5.5 pillow==13.0.0 shapely==2.2.0
git clone -q --depth 1 https://github.com/boaznahum/cubes-solutions /opt/repository
useradd -m draw
exec runuser -u draw -- env CUBE_GPU=1 LIMIT=900 PORT=8080 /opt/draw/bin/python /opt/repository/tools/cloud-hw/server.py
X
# no service account: the machine may do nothing in Google. Its port is open only inside the project's own network.
gcloud compute instances create card --zone="$zone" --machine-type=g2-standard-4 --maintenance-policy=TERMINATE --no-service-account --no-scopes \
  --max-run-duration="${hours}h" --instance-termination-action=DELETE --image-family=ubuntu-accelerator-2404-amd64-with-nvidia-580 \
  --image-project=ubuntu-os-accelerator-images --boot-disk-size=60GB --metadata-from-file=startup-script="$start"
ip=$(gcloud compute instances describe card --zone="$zone" --format='value(networkInterfaces[0].networkIP)')
gcloud run services update gate --region="$region" --network=default --subnet=default --vpc-egress=private-ranges-only --update-env-vars="GPU_URL=http://$ip:8080"
echo "Made. In about 5 minutes it draws. It deletes itself after $hours hours; earlier: bash vm.sh off"
