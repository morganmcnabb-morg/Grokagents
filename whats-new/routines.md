# Whats new Routines

## 1. Daily listening picks that learn from my Spotify

- **Schedule:** Daily around 8:00 AM local time (`0 8 * * *`, flexible ±15 min)
- **Goal:** Learn from recent Spotify listening and send a short set of verified podcast, article, and Substack picks.
- **Prompt:**

```
Run the daily listening loop for <user>.

1. Read `taste-profile.md` and `rec-log.md` in `/workspace/media-curator/listening-loop/`. If either file is missing, recreate it from the example templates before continuing.

2. Check Spotify in read-only mode: Recently played, Your Episodes, library shows, and listening progress. Never play, pause, follow, unfollow, save, or like anything. If Spotify is signed out, notify <user> and still send picks from the taste profile.

3. Update pending `rec-log.md` outcomes: mark a pick `played` or `finished` when Spotify shows that, or `skipped` after 7 days unplayed. Then update `taste-profile.md`: strengthen themes, shows, and guests behind played or finished picks; weaken themes that were repeatedly skipped; note self-found listening and listening volume; fold in chat feedback; append a dated changelog entry.

4. Recommend 2–3 picks while listening is light, rising to 5 when listening increases. Prefer mostly specific episodes, plus one stretch pick. Never repeat titles already in `rec-log.md` or shows already followed or played. Verify every URL with WebFetch or curl and drop 404s. Never invent titles. Log each new pick as `pending`.

5. Message <user> with one short line on recent plays, one line per pick (linked title plus a one-line reason tied to taste), and a short learning note when the taste profile shifts meaningfully.

Stay warm, short, and specific. Never subscribe, pay, comment, or contact anyone without explicit OK.
```
