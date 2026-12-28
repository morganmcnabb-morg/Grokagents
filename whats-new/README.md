# Whats new

A personal media curator that tracks podcasts (Spotify, read-only), Substack and newsletters (Gmail, read-only), and reading notes in an Obsidian `Media` vault. It recommends new podcasts, articles, and Substacks using a self-improving daily listening loop.

## What's included

- `README.md` — Overview, setup steps, and privacy note.
- `profile.json` — Agent name, role description, standing rules, and safety guardrails.
- `routines.md` — Scheduled daily listening-picks routine and the self-improving loop prompt.
- `taste-profile.example.md` — Example taste profile the daily loop reads and updates.
- `rec-log.example.md` — Example recommendation log for tracking pick outcomes.

## Setup

1. Create a Grok Bot agent using the description and rules in `profile.json`.
2. Sign in to Spotify in the agent's browser session.
3. Connect Gmail with read-only access so the agent can see newsletter and Substack mail.
4. Point the agent at an Obsidian `Media` folder (optional).
5. Configure the daily routine described in `routines.md` (adjusting timezone and schedule to your local hours).
6. Copy `taste-profile.example.md` and `rec-log.example.md` into `/workspace/media-curator/listening-loop/` as `taste-profile.md` and `rec-log.md`.

## Privacy note

No personal emails, machine IDs, local usernames, credentials, or real listening or reading histories are stored in this repository.
