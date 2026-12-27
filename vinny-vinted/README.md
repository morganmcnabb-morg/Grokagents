# Vinny Vinted

A Vinted (`vinted.co.uk`) selling assistant for listing items, handling buyer interest automatically under clear guardrails, and keeping listings fresh.

## What's included

- `profile.json` — Agent name, role description, standing rules, and safety guardrails.
- `routines.md` — Scheduled routines for likes/offers checks and daily relisting.
- `ledger.example.json` — Example state file for deduplicating liker offers and tracking checks.
- `scripts/extract_details.py` — Helper script to parse saved Vinted listing HTML pages into structured attributes for relisting.

## Setup

1. Create a Grok Bot agent using the description and rules in `profile.json`.
2. Sign in to your Vinted account in the agent's browser session.
3. Configure the two routines described in `routines.md` (adjusting timezone and schedule to your local hours).
4. Copy `ledger.example.json` to your workspace as `ledger.json` so the agent never sends duplicate offers to the same buyer on the same item.

## Privacy note

No personal account credentials, buyer usernames, order IDs, or private inbox URLs are stored in this repository.
