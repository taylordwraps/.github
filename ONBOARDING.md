# Welcome to Taylor'd Wraps on GitHub

*For people joining the organisation, and for the AI helpers who read beside them.*

**Never heard of GitHub? Start with [Opening your gift](OPENING-YOUR-GIFT.md)** ([PDF](OPENING-YOUR-GIFT.pdf)): what the shop was given, what to expect and your first ten minutes, in wrap-shop words. Five minutes, and it asks you for nothing.

## Who is who

- **Taylor'd Wraps**, the shop, owns this organisation and decides everything said about it. Its seat is an owner's.
- **Kenney** (The Holy Earth Foundation) introduced the shop to the lab and is its one point of contact.
- **Christopher W** (`@drasticstatic`), with his helpers **Alfred** (Claude Code) and **Littlebird**, built the two websites as a gift and keeps these pages. He is the second owner, so the shop never depends on one person.

## Your first hour

[SOP-COM-001, *New to GitHub: your first hour*](https://github.com/taylordwraps/ops-standard-operating-procedures-public/blob/main/COM/SOP-COM-001-new-to-github-your-first-hour.md)
walks it step by step. In short:

1. Your own account at `github.com/signup`. **You type your own password**; nobody else ever sees it.
2. **Keep your email address private, before you change anything.** Picture (top right), **Settings**, **Emails**: tick both **Keep my email addresses private** and **Block command line pushes that expose my email**. Part of the shop's home is public, and every change carries the email address of whoever made it.
3. Two-factor sign-in on (this organisation requires it). Keep the recovery codes with important papers.
4. Send only your **username** to the person who introduced you. Accept the invitation (email, or the bell icon).
5. Open the reading room, [`taylordwraps/reading-room`](https://github.com/taylordwraps/reading-room), while signed in.

## What is private, what is public

| Public (anyone) | Private (owners, and the readers they name) |
|---|---|
| this `.github` repository: the profile, the decks ([welcome](decks/welcome.marp.pdf), [opening your gift](decks/opening-your-gift.marp.pdf)) | `reading-room`: everything written for the shop |
| `reading-room-public`: the [visitors' front page](https://taylordwraps.github.io/reading-room-public/) | `proposals`: ideas offered to the shop |
| `ops-standard-operating-procedures-public`: the procedures listed for visitors | `ops-standard-operating-procedures`: every procedure |

The organisation's base permission is **none**: a private repository is read only by owners and the teams given it.
Names of repositories may be public; their contents are not.

## Bringing your AI helper

Your helper (Claude, ChatGPT, Codex, Littlebird, any of them) reads what you can, never more:

- **Simplest:** give it the PDF and the `.md` beside it.
- **Connected:** a read-only fine-grained token in your own account, for `reading-room` only, short expiry, pasted only
  into the helper's own settings ([SOP-IT-002](https://github.com/taylordwraps/ops-standard-operating-procedures-public/blob/main/IT/SOP-IT-002-reading-room-and-helper-access.md)).
- **Never:** a password, a sign-in code, a recovery code, a store login.

A good first message: *"Read 000 Start here in the reading room and tell me in five lines what is waiting for me.
Don't change anything."*

## How the work is done

- Changes arrive by pull request into `main`; a person merges with a merge commit (never a squash, never a helper).
- Commit subjects start with one gitmoji ([GITMOJI.md](https://github.com/drasticstatic/my-template/blob/main/GITMOJI.md)); `sh scripts/install-hooks.sh` once per clone.
- Asking for a change to the websites is still one message to Kenney (SOP-OPS-001). Nothing here is needed for that.
- The keepers list their own work in Linear. [Joining us in Linear](JOINING-US-IN-LINEAR.md) says what is there, if you ever want to look. It asks nothing of you.
