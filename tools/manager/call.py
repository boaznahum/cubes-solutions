#!/usr/bin/env python3
"""Ring Boaz's phone through Twilio (Boaz, 2026-12-26: "I need a phone call"). The message itself stands in the chat.

  python3 tools/manager/call.py check   is the key right? Calls nobody
  python3 tools/manager/call.py "The Polaris clip is ready"   one call: says it slowly, three times

Runs only in the cloud environment "cubes-solutions": the proxy adds the key to api.twilio.com, so it is in no file here.
The numbers are not here either: both are those of the first call in the account's log, the test that Boaz made
on Twilio's page on 2026-12-26 (a trial account has no number of its own in the lists).
A trial account refuses the parameters "Twiml" and "Timeout" (400, tried on 2026-12-27), so the words go in the address
of Twilio's own echo page. If that is refused too, the call plays Twilio's sample speech.
Rules of the trial: https://www.twilio.com/docs/usage/trials/try-out-voice (75 minutes in all, 30 days).
The words go to Twilio and stand in its log: nothing private.
Only for something Boaz waits for, and not at night.
"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from xml.sax.saxutils import escape

API = "https://api.twilio.com/2010-04-01"
ECHO = "http://twimlets.com/echo?"
SAMPLE = "https://webhooks.twilio.com/v1/Voice/Template/voice_text_to_speech"
ENDED = ("completed", "no-answer", "busy", "failed", "canceled")


def ask(path, data=None, soft=False):
    body = urllib.parse.urlencode(data).encode() if data else None
    try:
        with urllib.request.urlopen(urllib.request.Request(API + path, body), timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            said = json.load(e).get("message", "")
        except ValueError:
            said = ""
        said = "Twilio says %d: %s" % (e.code, re.sub(r"\+?\d{7,}|AC\w{8,}", "...", said))
        if not soft:
            sys.exit(said)
        print(said)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    account = ask("/Accounts.json")["accounts"][0]
    base = "/Accounts/" + account["sid"]
    calls = ask(base + "/Calls.json?PageSize=1000")["calls"]
    if not calls:
        sys.exit("No call in the log yet: Boaz makes one on Twilio's page, \"Try out voice\"")
    print("Account %s, %s. Calls in the log: %d." % (account["status"], account["type"], len(calls)))
    if sys.argv[1] == "check":
        return
    words = '<Pause length="1"/><Say language="en-US">%s</Say>' % escape("Hello Boaz. " + sys.argv[1] + ". Please look at the chat.")
    who = {"To": calls[-1]["to"], "From": calls[-1]["from"]}
    url = ECHO + urllib.parse.urlencode({"Twiml": "<Response>%s</Response>" % (words * 3)})
    call = ask(base + "/Calls.json", {**who, "Url": url}, soft=True) or ask(base + "/Calls.json", {**who, "Url": SAMPLE})
    for _ in range(11):  # under a minute
        time.sleep(5)
        now = ask("%s/Calls/%s.json" % (base, call["sid"]))
        if now["status"] in ENDED:
            break
    print("Call: %s, %s s." % (now["status"], now["duration"]))


main()
