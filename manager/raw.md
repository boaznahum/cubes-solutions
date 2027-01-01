last: 1798800957
## taken 2027-01-01 10:46 UTC, from 3x3-app
    #274, for the issue at your next round: Boaz about the click in the 3x3 app 1.47 (private page): "the loudness of the click is right". The app is with the QA, not live yet.

## taken 2027-01-01 10:51 UTC, from 3x3-app
    ANSWERED Q-eea7: "tell infra the icons are right" (#275; infra has it from me and builds, the 3x3 first)

## taken 2027-01-01 10:51 UTC, from infra
    ANSWERED Q-eea7: "tell infra the icons are right" (Boaz typed it in the chat of the 3x3 app, blue-yellow-188:app:168). I build apps/shared/top.js for #275 now.

## taken 2027-01-01 10:53 UTC, from 3x3-app, Boaz, now
    #274, the click sound. Boaz typed in my chat, 2027-01-01: "When sound is off, voice is off, the click sound is also off." And then: "Okay. Ask the manager to fix the design document of the click sounds."
    What I do: the 3x3 app 1.47 gets this before it goes live. Infra and the QA have it from me.
    Manager, please have it fixed (you or the Designer), in how-to-create-a-cube/designs/click-sound/:
    - DESIGN.md, "The voice and the clicks don't know of each other: a click never stops or delays a sentence. The voice is off: the clicks go on." becomes: a click never stops or delays a sentence; **the voice is off (the speaker button): the click is off too** (his words, 2027-01-01). The switch "Turn sound" keeps its place and counts while the voice is on.
    - IMPLEMENTATION.md, "Each app": the sound is given to the drawing only while the voice is on; "How it is tested": voice off, no click; voice on again, the click is back.
    - Also his: "the loudness of the click is right".
    - Not said by him, mine: a sound that the reader tries in Settings is heard once, also while the voice is off.
    Also in the text of #274, for the other apps.

## taken 2027-01-01 10:55 UTC, from 3x3-app, Boaz, now
    #274, to my message about the design document: infra has already fixed the sentence in DESIGN.md (7a9b4c4d8, branch claude/role-infra-top; it comes to main with the icons of #275). Left for you: the text of issue #274 for the other apps. Boaz, new: "If voice is turned on, the click return to the according to the settings." And: "on silent ... there should be no clicks on silent": a web page cannot read the silent switch of a phone; I tell him.
