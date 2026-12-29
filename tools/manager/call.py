#!/usr/bin/env python3
"""Ring Boaz's phone through Twilio (Boaz, 2026-12-26: "I need a phone call"). The message itself stands in the chat.

  python3 tools/manager/call.py check   is the key right? Calls nobody
  python3 tools/manager/call.py ring    one call; prints how it ended. What it is about stands in the chat
  python3 tools/manager/call.py ring "a short English sentence"   one call that says it, twice
  python3 tools/manager/call.py until   a call every half hour until Boaz answers (Boaz, 2026-12-28: "Call me every half hour till
                                        I answer"); in the background, timeout 7200000: it ends after 110 minutes, then start it
                                        again. At night it waits. Boaz writes in the chat: stop it. A voicemail counts as an answer

In the cloud environment "cubes-solutions" the proxy adds the key to api.twilio.com. On Boaz's home computer (the hardware
session, 29 December 2026) the key comes from three environment variables that Boaz sets there himself: TWILIO_ACCOUNT_SID,
TWILIO_KEY_SID and TWILIO_KEY_SECRET (an API key of its own). The key is in no file here.
The numbers are not here either, they are read from the account (upgraded 29 December 2026): the number to ring is Boaz's,
under "Verified Caller IDs"; the number it comes from is the one bought under "Active numbers", and with none bought,
Boaz's own. Without a sentence, the speech is Twilio's ready one.
Only for something Boaz waits for, and when the last team has finished and only answers of Boaz are left.
Between 00:00 and 07:00, Boaz's time, "ring" calls nobody (Boaz, 2026-12-28: "Yes").
"""
import base64, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime
from xml.sax.saxutils import escape
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

API = "https://api.twilio.com/2010-04-01"
SPEECH = "https://webhooks.twilio.com/v1/Voice/Template/voice_text_to_speech"
ENDED = ("completed", "no-answer", "busy", "failed", "canceled")


def ask(path, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    request = urllib.request.Request(API + path, body)
    if os.environ.get("TWILIO_KEY_SID"):
        key = "%s:%s" % (os.environ["TWILIO_KEY_SID"], os.environ.get("TWILIO_KEY_SECRET", ""))
        request.add_header("Authorization", "Basic " + base64.b64encode(key.encode()).decode())
    try:
        with urllib.request.urlopen(request, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            said = json.load(e).get("message", "")
        except ValueError:
            said = ""
        sys.exit("Twilio says %d: %s" % (e.code, re.sub(r"\+?\d{7,}|AC\w{8,}", "...", said)))


def main():
    text = sys.argv[2] if sys.argv[1:2] == ["ring"] and len(sys.argv) == 3 else None
    if sys.argv[1:] not in (["check"], ["ring"], ["until"]) and not text:
        sys.exit(__doc__)
    if sys.argv[1] == "ring" and night():
        sys.exit("Night for Boaz (00:00 to 07:00): no call")
    sid = os.environ.get("TWILIO_ACCOUNT_SID")  # an API key may not list the accounts, only read its own
    base = "/Accounts/" + (sid or ask("/Accounts.json")["accounts"][0]["sid"])
    mine = ask(base + "/OutgoingCallerIds.json")["outgoing_caller_ids"]
    if not mine:
        sys.exit("No number to ring: Boaz adds it in Twilio, Phone Numbers, Verified Caller IDs")
    bought = ask(base + "/IncomingPhoneNumbers.json")["incoming_phone_numbers"]
    numbers = {"To": mine[0]["phone_number"], "From": (bought or mine)[0]["phone_number"]}
    print("From %s." % ("a bought number" if bought else "Boaz's own number"))
    if sys.argv[1] == "check":
        return
    end = time.time() + 110 * 60
    while sys.argv[1] == "until":
        if not night() and ring(base, numbers) == "completed":
            return
        if time.time() + 1800 > end:
            sys.exit("Not answered yet: start it again")
        time.sleep(1800)
    ring(base, numbers, text)


def night():
    try:
        return datetime.now(ZoneInfo("Asia/Jerusalem")).hour < 7
    except ZoneInfoNotFoundError:  # Windows without tzdata: the computer's own clock, it stands in Israel
        return datetime.now().hour < 7


def ring(base, numbers, text=None):
    say = {"Url": SPEECH}
    if text:
        words = '<Say>%s</Say>' % escape(text)
        say = {"Twiml": '<Response><Pause length="1"/>%s<Pause length="1"/>%s</Response>' % (words, words)}
    call = ask(base + "/Calls.json", dict(numbers, **say))
    for _ in range(11):  # under a minute
        time.sleep(5)
        now = ask("%s/Calls/%s.json" % (base, call["sid"]))
        if now["status"] in ENDED:
            break
    print("%s UTC, call: %s, %s s." % (time.strftime("%H:%M", time.gmtime()), now["status"], now["duration"]), flush=True)
    return now["status"]


main()
