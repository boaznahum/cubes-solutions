#!/usr/bin/env python3
"""Ring Boaz's phone with a short spoken message, through Twilio (Boaz, 2026-12-26: "I need a phone call").

  python3 tools/manager/call.py check                      is the key right? Calls nobody
  python3 tools/manager/call.py "The new picture is ready"  one call, says the sentence twice

Runs only in the cloud environment "cubes-solutions": the proxy adds the key to api.twilio.com, so it is in no file here.
The numbers are not here either: from = the account's own number, to = the number confirmed in the account.
A call that is answered costs money or trial credit. Only for something Boaz waits for, and not at night.
"""
import json, re, sys, urllib.error, urllib.parse, urllib.request
from xml.sax.saxutils import escape

API = "https://api.twilio.com/2010-04-01"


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


def only(things, what):
    if len(things) != 1:
        sys.exit("%d %s in the account, expected 1" % (len(things), what))
    return things[0]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    account = only(ask("/Accounts.json")["accounts"], "accounts")
    base = "/Accounts/" + account["sid"]
    own = only(ask(base + "/IncomingPhoneNumbers.json")["incoming_phone_numbers"], "own numbers")["phone_number"]
    to = only(ask(base + "/OutgoingCallerIds.json")["outgoing_caller_ids"], "confirmed numbers")["phone_number"]
    print("Account %s, %s. One own number, one confirmed number." % (account["status"], account["type"]))
    if sys.argv[1] == "check":
        return
    say = "<Say>%s</Say>" % escape("Hello Boaz. " + sys.argv[1])
    call = ask(base + "/Calls.json", {"To": to, "From": own, "Timeout": 25, "Twiml": "<Response>%s<Pause/>%s</Response>" % (say, say)})
    print("Call:", call["status"])


main()
