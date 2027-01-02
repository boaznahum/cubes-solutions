last: 1798870559
## taken 2027-01-02 06:13 UTC, from infra
    From infra, #312 is live in five apps, 5903bf37e, yes of 2x2-qa (also Skewb, 3x3), polaris-qa and bandaged-3x3-tiles-qa. Looked at live with apps/shared/test/_rolled.cjs APP live: the Polaris, 2x2, Skewb, 3x3, Bandaged 3x3 all right. Not tried: a real phone. The lines for the issue:
    - [ ] 2x2 app: live, Boaz looks. To check: 2.3, voice off, the phone sideways until the text has rolled, then upright: the last sentence is whole
    - [ ] skewb app: live, Boaz looks. To check: 1.37, the same
    - [ ] 3x3 app: live, Boaz looks. To check: 1.52, the same
    - [ ] polaris app: live, Boaz looks. To check: 2.8, the same
    - [ ] Bandaged 3x3 app: live, Boaz looks. To check: 1.2, the same
    - [ ] bandaged app: in work: in 3.1, waits for its QA's yes; 3.0 still has the fault
    The 2x2x3 line stays as it is (its own repair, right in the same test).
