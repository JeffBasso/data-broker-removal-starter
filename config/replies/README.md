# config/replies/

Tailored answers to stalling brokers, written by the weekly review as a PR. Merging the PR is the owner's approval;
the next weekly run queues each one once, and it goes out with the other follow-ups when sending is on.

One file per answer, e.g. `2026-12-16-spokeo.json`:

```json
{"ref": "req-xxxxxxxx", "why": "They asked which state the record is in.", "replaces_auto": true,
 "body": "Thank you for your reply. ..."}
```

Only the name, the opt-out email and the general location may appear. A body with a phone number, date, street
address, ID number, link or other email address is refused and listed in the weekly summary.
