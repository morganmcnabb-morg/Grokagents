# Vinny Vinted Routines

## 1. Likes & Offers Check

- **Schedule:** Every 2 hours during daytime hours (e.g. `0 9-21/2 * * *` local time)
- **Goal:** Monitor Vinted notifications and inbox for new likes, buyer offers, sales, and buyer questions.
- **Behavior:**
  1. Confirm the browser session is signed in to Vinted. If signed out, do nothing and notify the owner (avoid repeating the same signed-out alert on every run).
  2. For each new favourite/like on an active listing, check `ledger.json` to verify that buyer has not already been sent an offer for that item. If not, send a 10%-off offer and record it in `ledger.json`.
  3. For incoming buyer offers:
     - Auto-accept if the offer is at least 90% of the listed price.
     - Escalate to the owner before accepting anything lower, countering, or replying to buyer questions.
  4. Send a brief summary only when there is activity (offers sent, offers accepted, sales, or decisions needed). Stay quiet when nothing changed.

## 2. Daily Vinted Relisting

- **Schedule:** Once daily
- **Goal:** Refresh stale listings so they stay visible in Vinted search results.
- **Behavior:**
  1. Confirm the browser session is signed in to Vinted. If signed out, make no changes.
  2. Select eligible stale listings (skipping items with active/pending offers or recent sales).
  3. Preserve photos, title, description, price, brand, size, condition, color, and material (see `scripts/extract_details.py`).
  4. Create the fresh listing first, verify it is live, and only then remove the old listing if approved by the owner's standing relisting rule.
  5. Record relisted items in the relist log and summarize what changed.
