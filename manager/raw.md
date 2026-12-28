last: 1798491966
## taken 2026-12-28 21:04 UTC, from temp-google-key
    Google voice key: done. Boaz made a new Text-to-Speech key and saved it as the network secret of the environment cubes-solutions (texttospeech.googleapis.com, X-Goog-Api-Key), in place of the old one.
    - Tested: English and Hebrew (Umbriel) sentences have real sound. Boaz then wrote "deleted" (taken as: the old key, in Google); every check for the next 8 minutes still worked. Not seen from here: the key list in Google.
    - Windows: Boaz saved the new key with save-google-key.ps1 and says the test there prints "works".
    - request_credential can't save the header X-Goog-Api-Key: a next key goes in the environment's settings on claude.ai, Network secrets.
    - Nothing changed on main. This session can be archived.
