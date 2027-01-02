last: 1798874663
## taken 2027-01-02 07:24 UTC, from bandaged-qa, now
    **Bandaged QA:** _slow on the live 3.1: GREEN (run against the site itself; the shared script only tests the local copy, for infra: it ignores "live"). The 21: one likely cause, not proven for all: many test parts loading the site at once from this container (waits of 20-30 s ran out, one 502, one page crash). Two did not say timeout (#75 end of a cyan outline, #262 "Cube 1" missing); both pass alone. We rest.
