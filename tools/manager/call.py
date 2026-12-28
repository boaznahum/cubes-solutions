#!/usr/bin/env python3
"""Ring Boaz's phone through Twilio (Boaz, 2026-12-26: "I need a phone call"). The message itself stands in the chat.

  python3 tools/manager/call.py check   is the key right? Calls nobody
  python3 tools/manager/call.py ring    one call; prints how it ended. What it is about stands in the chat
  python3 tools/manager/call.py until   a call every half hour until Boaz answers (Boaz, 2026-12-28: "Call me every half hour till
                                        I answer"); in the background, timeout 7200000: it ends after 110 minutes, then start it
                                        again. At night it waits. Boaz writes in the chat: stop it. A voicemail counts as an answer

Runs only in the cloud environment "cubes-solutions": the proxy adds the key to api.twilio.com, so it is in no file here.
The numbers are not here either: both are those of the first call in the account's log, the test that Boaz made
on Twilio's page on 2026-12-26 (a trial account has no number of its own in the lists).
A trial account plays Twilio's own ready speech. Our own words didn't work on 2026-12-27: "Twiml" and "Timeout" are
refused (400), and with the address of Twilio's demo or echo page the call only says that something is wrong with the URL.
Rules of the trial: https://www.twilio.com/docs/usage/trials/try-out-voice (75 minutes in all, 30 days).
Only for something Boaz waits for, and when the last team has finished and only answers of Boaz are left.
Between 23:00 and 8:00, Boaz's time, "ring" calls nobody (Boaz, 2026-12-28: "Yes").
"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

API = "https://api.twilio.com/2010-04-01"
SPEECH = "https://webhooks.twilio.com/v1/Voice/Template/voice_text_to_speech"
ENDED = ("completed", "no-answer", "busy", "failed", "canceled")


def ask(path, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    try:
        with urllib.request.urlopen(urllib.request.Request(API + path, body), timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            said = json.load(e).get("message", "")
        except ValueError:
            said = ""
        sys.exit("Twilio says %d: %s" % (e.code, re.sub(r"\+?\d{7,}|AC\w{8,}", "...", said)))


def main():
    if sys.argv[1:] not in (["check"], ["ring"], ["until"]):
        sys.exit(__doc__)
    if sys.argv[1] == "ring" and night():
        sys.exit("Night for Boaz (23:00 to 8:00): no call")
    account = ask("/Accounts.json")["accounts"][0]
    base = "/Accounts/" + account["sid"]
    calls = ask(base + "/Calls.json?PageSize=1000")["calls"]
    if not calls:
        sys.exit("No call in the log yet: Boaz makes one on Twilio's page, \"Try out voice\"")
    print("Account %s, %s. Calls in the log: %d." % (account["status"], account["type"], len(calls)))
    if sys.argv[1] == "check":
        return
    end = time.time() + 110 * 60
    while sys.argv[1] == "until":
        if not night() and ring(base, calls) == "completed":
            return
        if time.time() + 1800 > end:
            sys.exit("Not answered yet: start it again")
        time.sleep(1800)
    ring(base, calls)


def night():
    return not 8 <= datetime.now(ZoneInfo("Asia/Jerusalem")).hour < 23


def ring(base, calls):
    call = ask(base + "/Calls.json", {"To": calls[-1]["to"], "From": calls[-1]["from"], "Url": SPEECH})
    for _ in range(11):  # under a minute
        time.sleep(5)
        now = ask("%s/Calls/%s.json" % (base, call["sid"]))
        if now["status"] in ENDED:
            break
    print("%s UTC, call: %s, %s s." % (time.strftime("%H:%M", time.gmtime()), now["status"], now["duration"]), flush=True)
    return now["status"]


main()
