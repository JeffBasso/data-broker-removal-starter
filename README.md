# data-broker-removal-starter

Get your personal details removed from data broker and people-search sites, automatically, about 20 companies a week.
Your copy of this repo holds your settings and the log of every request. The removal tool itself lives in
[jeffbasso/data-broker-removal](https://github.com/jeffbasso/data-broker-removal); your copy runs a fixed version of it.
You never need to fork or copy the tool.

> [!IMPORTANT]
> **Before you start, three rules:**
>
> 1. **Make your copy PRIVATE.** Use the green **Use this template** button and pick **Private**. Your copy will hold
>    your name and every letter sent. Don't fork this repo: forks of a public repo are public.
> 2. **Make a brand-new Gmail account just for this.** Never use your personal email. Hundreds of companies will get
>    this address, the weekly job reads and sorts its mail for you, and GitHub holds its app password.
>    Create it here: <https://accounts.google.com/signup>
> 3. **Passwords go only into GitHub's Secrets tab.** Never into a file, an issue or a chat.

Nothing is sent to any company until you turn sending on yourself (step 6).

## Setup (about 20 minutes)

1. **Make your private copy.** Press **Use this template** → **Create a new repository** at the top of this page
   (or open <https://github.com/new?template_name=data-broker-removal-starter&template_owner=JeffBasso>).
   Name it `data-broker-removal-config`, choose **Private**, press **Create repository**.
   Your copy opens a **"Start here"** issue with all the steps below as direct links to your own repo's pages.

2. **Prepare the new Gmail account.**
   - Turn on 2-Step Verification: <https://myaccount.google.com/signinoptions/twosv>
   - Make an app password named `data-broker-removal`: <https://myaccount.google.com/apppasswords>.
     Google shows it once; keep the tab open for step 4.

3. **Answer the setup questions.** In your copy: **Actions** tab → **Set up my profile** → **Run workflow**
   ([this link works from your copy](../../actions/workflows/setup.yml)). Fill in:
   - your full legal name,
   - the new Gmail address,
   - your US state (or your country),
   - your city (optional),

   tick the box, press the green **Run workflow**. It saves `config/profile.json` in your copy. Run it again to fix a typo.
   Nothing else about you is ever needed: no street address, birthday, phone number or ID.

   *Prefer your own computer?* Clone your copy and run `python3 scripts/setup_profile.py`. It asks the same questions.
   Commit and push `config/profile.json`.

4. **Three settings in your copy.**
   - **Settings → Actions → General → Workflow permissions → Read and write permissions → Save**
     ([link from your copy](../../settings/actions)).
   - **Settings → Secrets and variables → Actions** ([link from your copy](../../settings/secrets/actions)):
     - *Secrets* tab → **New repository secret** → name `GMAIL_APP_PASSWORD`, value the app password from step 2.
     - *Variables* tab → **New repository variable** → name `READ_INBOX`, value `true`.

5. **Test.** **Actions** → **Weekly broker run** → **Run workflow** ([link from your copy](../../actions/workflows/weekly.yml)):
   - mode `test-email`: sends one email from the new Gmail box to itself. Check it arrived.
   - mode `run`: drafts your first 20 letters into `records/outbox/` without sending. Open a few and read them.

6. **Turn on sending** when the drafts look right: *Variables* tab → **New repository variable** →
   `SENDING_ENABLED` = `true`. From then on it runs every Tuesday: sends up to 20 letters, reads replies, chases
   companies that stall, and keeps the inbox tidy. Your weekly summary is in `records/WEEKLY_SUMMARY.md`.

Stuck? The full guide with troubleshooting is
[docs/SETUP.md in the tool repo](https://github.com/jeffbasso/data-broker-removal/blob/main/docs/SETUP.md).

## What's in here

| Path | What it is |
|---|---|
| `config/profile.json` | You: name, the new Gmail address, state, optional city. Made by setup. |
| `config/profile.example.json` | What the profile looks like, if you'd rather write it by hand. |
| `config/replies/` | Optional tailored answers to companies that stall (see its README). |
| `records/` | The request log. Only the weekly run writes here. |
| `.github/workflows/setup.yml` | **Set up my profile**: the questions form. |
| `.github/workflows/weekly.yml` | **Weekly broker run**: Tuesdays. `TOOL_REF` is the tool version you run. |
| `.github/workflows/welcome.yml` | Opens the "Start here" issue once, when you make your copy. |

## Updating the tool

`TOOL_REF` in `.github/workflows/weekly.yml` pins the exact tool version. Nothing changes until you edit that line.
To update, read what changed in the [tool's commits](https://github.com/jeffbasso/data-broker-removal/commits/main),
then paste the newer commit's full SHA there.

## Good to know

- A sent letter is not a deletion. Search for yourself on the big people-search sites now and then.
- Some sites only take a web form or want a CAPTCHA; the weekly summary lists them for you to do by hand.
- Click confirmation links only when they go to the company's own website. Never send ID.
