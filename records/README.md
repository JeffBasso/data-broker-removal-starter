# records/

The request log. **Only the weekly GitHub Action writes here.** Humans and Claude read it.

- `state.json` – every broker, every request, every reply (the tool's `FDB_HOME`)
- `outbox/*.eml` – letters and follow-ups waiting to be sent
- `outbox/send.html`, `outbox/forms.html` – click-to-send and web-form helper pages (download and open locally)
- `WEEKLY_SUMMARY.md` – what the last run did
