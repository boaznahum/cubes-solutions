#!/bin/bash
# Runs setup.sh, strong.sh, secret.sh, vm.sh and remove.sh here without Google: a stand-in for gcloud gives made-up answers, and lets the real gcloud
# check the words and flags of each command, without an account and with the network cut off. Nothing is made anywhere.
#     bash tools/cloud-hw/test_setup.sh
here=$(cd "$(dirname "$0")" && pwd); dir=$(mktemp -d); trap 'rm -rf "$dir"' EXIT
export REAL=$(command -v gcloud) T=$dir
[ -n "$REAL" ] || { echo "needs gcloud"; exit 2; }
cat > "$dir/gcloud" <<'X'
#!/bin/bash
[ -t 0 ] || { [[ "$*" == *--data-file=-* ]] && cat > "$T/secret"; }
echo "$*" >> "$T/calls"
printf "%s\0" "$@" > "$(mktemp "$T/call.XXXXXX")"          # for the real gcloud, later
case "$*" in
  "billing accounts list"*) printf 'AAAAAA-000000-AAAAAA\tMy Billing Account\n' ;;
  "billing accounts describe"*) echo ILS ;;
  "projects list"*) cat "$T/project" 2>/dev/null ;;
  "projects create"*) echo "$3" > "$T/project" ;;
  "iam service-accounts describe"*|"secrets describe"*|"artifacts repositories describe"*) exit 1 ;;
  "secrets versions access"*) cat "$T/secret" ;;
  "secrets versions add"*basename*) echo 3 ;;
  "secrets versions list"*destroyed*) printf '2\n1\n' ;;
  "run services update gate"*--update-secrets=GATE_KEY=gate-key:3*) [ -f "$T/stuck" ] || cp "$T/secret" "$T/gate-has" ;;
  "run deploy card"*europe-west1\ *) echo "no quota" >&2; exit 1 ;;
  "run deploy strong"*) [ ! -f "$T/nocard" ] && [[ "$*" != *europe-west4\ * ]] || { echo "no quota" >&2; exit 1; }; touch "$T/strong" ;;
  "run services delete strong"*) rm -f "$T/strong" ;;
  "run services list"*=strong*) [ ! -f "$T/strong" ] || echo europe-west1 ;;
  "logging read"*) [ ! -f "$T/drawn" ] || echo abc123 ;;
  "run services describe"*image*) echo europe-west1-docker.pkg.dev/p/cloud-hw/draw:1 ;;
  "run services describe"*) echo "https://$4-abc-ew.a.run.app" ;;
  "run services list"*) echo europe-west4 ;;
  "billing projects describe"*) echo AAAAAA-000000-AAAAAA ;;
  "billing budgets list"*) [ -f "$T/made" ] && echo billingAccounts/AAAAAA-000000-AAAAAA/budgets/1 ;;
  "billing budgets create"*) touch "$T/made" ;;
  "compute instances describe"*) echo 10.0.0.2 ;;
esac
exit 0
X
cat > "$dir/curl" <<'X'
#!/bin/bash
read -r _ key; [ "$key" = "$(cat "$T/gate-has")" ] && printf 200 || printf 403      # the gate
X
chmod +x "$dir/gcloud" "$dir/curl"; export PATH=$dir:$PATH; touch "$dir/bad"; bad=0
sleep() { :; }; export -f sleep
check() { if eval "$2"; then echo "ok  $1"; else echo "BAD $1"; bad=1; fi; }
printf '\n  \nno\n' | bash "$here/setup.sh" > "$dir/out0" 2>&1; check "setup: without yes nothing is made" '! grep -qE "create|enable|deploy|link" "$T/calls"'
echo ' Yes ' | bash "$here/setup.sh" > "$dir/out" 2>&1; code=$?
check "setup: to the end" '[ $code = 0 ] && grep -q READY "$T/out"'
check "setup: the secret has 64 letters and is shown" '[ "$(wc -c < "$T/secret")" = 64 ] && grep -q "$(cat "$T/secret")" "$T/out"'
check "setup: the names of the service accounts have 6 to 30 letters" '[ "$(grep -cE "service-accounts create [a-z][a-z0-9-]{4,28}[a-z0-9]$" "$T/calls")" = 3 ]'
check "setup: no card in the first region, so the second one" 'grep -q "run deploy card.*europe-west4" "$T/calls" && ! grep -q "run deploy card.*us-central1" "$T/calls"'
check "setup: the budget alarm is before the machine" '[ "$(grep -n "budgets create" "$T/calls" | cut -d: -f1)" -lt "$(grep -n "run deploy" "$T/calls" | head -1 | cut -d: -f1)" ]'
check "setup: the card is private, one at most, none when idle" 'grep "run deploy card" "$T/calls" | grep -e --no-allow-unauthenticated | grep -e --max=1 | grep -qe --min-instances=0'
gate() { grep "services update gate" "$T/now" | tail -1 | grep -q "GPU_URL=https://$1-abc"; }      # where the gate sends the orders at the end
strong() { : > "$T/calls"; echo "$1" | bash "$here/strong.sh" ${2:-} > "$T/$3" 2>&1; code=$?; cp "$T/calls" "$T/now"; cat "$T/calls" >> "$T/all"; }
cp "$dir/calls" "$dir/all"
strong no "" out6; check "strong: without yes nothing is made or changed" '[ $code = 1 ] && ! grep -qE "deploy|update|delete" "$T/now"'
touch "$dir/drawn"; strong " YES" "" out7
check "strong: no card in the first region, so the second one; the test is waited for" '[ $code = 0 ] && grep -q "READY (europe-west1)" "$T/out7" && grep -q "The test is done" "$T/out7"'
check "strong: private, one at most, none when idle" 'grep "deploy strong" "$T/now" | tail -1 | grep -e --no-allow-unauthenticated | grep -e --max=1 | grep -qe --min-instances=0'
check "strong: the gate asked the strong card, and at the end the reserve again" 'grep -q "GPU_URL=https://strong-abc" "$T/now" && gate card'
check "strong: gone by itself, the reserve untouched" '[ ! -f "$T/strong" ] && ! grep -qE "(delete|deploy) (card|gate)" "$T/now"'
rm "$dir/drawn"; strong yes "" out8; check "strong: no test comes, gone too" '[ $code = 0 ] && grep -q "No test came" "$T/out8" && [ ! -f "$T/strong" ] && gate card'
touch "$dir/nocard"; strong yes "" out9; rm "$dir/nocard"
check "strong: no such card anywhere, a clear end and nothing left" '[ $code = 1 ] && grep -q "Google gave no such card" "$T/out9" && [ ! -f "$T/strong" ] && ! grep -q "GPU_URL=https://strong-abc" "$T/now" && gate card'
touch "$dir/strong"; strong "" off out10; check "strong off: gone, the gate back" '[ $code = 0 ] && [ ! -f "$T/strong" ] && gate card'
secret() { : > "$T/calls"; echo "$1" | bash "$here/secret.sh" > "$T/$2" 2>&1; code=$?; cp "$T/calls" "$T/now"; cat "$T/calls" >> "$T/all"; }
cp "$dir/secret" "$dir/gate-has"; cp "$dir/secret" "$dir/first"
secret no out11; check "secret: without yes nothing changes" '[ $code = 1 ] && ! grep -qE "versions add|update|destroy" "$T/now"'
secret Yes out12; check "secret: a new one of 64 letters, shown once, the old one not" '[ $code = 0 ] && [ "$(wc -c < "$T/secret")" = 64 ] && ! cmp -s "$T/secret" "$T/first" && [ "$(grep -c "$(cat "$T/secret")" "$T/out12")" = 1 ] && ! grep -q "$(cat "$T/first")" "$T/out12"'
check "secret: the gate has the new one, the old ones are destroyed, the new one isn't" 'cmp -s "$T/secret" "$T/gate-has" && [ "$(grep -oE "versions destroy [0-9]+" "$T/now" | tr "\n" " ")" = "versions destroy 2 versions destroy 1 " ]'
touch "$dir/stuck"; secret yes out13; rm "$dir/stuck"; check "secret: the gate doesn't take it: a clear end, nothing destroyed" '[ $code = 1 ] && grep -q "Run the same line again" "$T/out13" && ! grep -q "versions destroy" "$T/now"'
mv "$dir/all" "$dir/calls"
echo yes | bash "$here/vm.sh" 2 > "$dir/out2" 2>&1; check "vm: made, with its end" 'grep "instances create" "$T/calls" | grep -e --max-run-duration=2h | grep -qe --instance-termination-action=DELETE'
bash "$here/vm.sh" off > "$dir/out3" 2>&1; check "vm off: deleted" 'grep -q "instances delete card" "$T/calls"'
echo no | bash "$here/remove.sh" > "$dir/out4" 2>&1; check "remove: without yes nothing goes" '! grep -qE "projects delete|unlink" "$T/calls"'
echo yes | bash "$here/remove.sh" > "$dir/out5" 2>&1; check "remove: alarm, billing and project go" 'grep -q "budgets delete" "$T/calls" && grep -q "projects unlink" "$T/calls" && grep -q "projects delete" "$T/calls"'
flags() {     # a wrong word or flag stops gcloud at once; a good command waits for the network that isn't there
  local words; mapfile -d '' words < "$1"
  CLOUDSDK_CONFIG=$(mktemp -d -p "$T") CLOUDSDK_AUTH_ACCESS_TOKEN=none CLOUDSDK_PROXY_TYPE=http CLOUDSDK_PROXY_ADDRESS=127.0.0.1 CLOUDSDK_PROXY_PORT=9 \
    CLOUDSDK_CORE_DISABLE_PROMPTS=1 timeout 6 "$REAL" "${words[@]}" </dev/null 2>&1 | grep -E -A2 'ERROR: \(gcloud[^)]*\) *(unrecognized|Invalid|argument|Exactly|At most|At least|No such)|must be specified' |
    sed "s|^|${words[*]}: |" >> "$T/bad"
}
export -f flags; md5sum "$T"/call.* | sort | awk '!was[$1]++ { print $2 }' | xargs -P 6 -I{} bash -c 'flags {}'
check "gcloud knows every flag ($(md5sum "$T"/call.* | cut -c1-32 | sort -u | wc -l) different commands)" '[ ! -s "$T/bad" ]'
[ $bad = 0 ] || { cat "$dir/bad"; tail -n 5 "$dir"/out*; }
exit $bad
