# Dynasty Dashboard: Live Scoring

A small website that shows your Sleeper league's real scores as they happen. There is nothing to install, build or pay for, and no password or key.

## Put it online with GitHub Pages (about 5 minutes)

1. Sign in at github.com and create a new repository. Name it something like `dynasty-live` and make it **Public**. Free accounts can only use Pages on public repositories.
2. On the new repository's page, choose **uploading an existing file**. Unzip this folder, drag **everything inside it** onto that page, and press **Commit changes**.
3. Open **Settings**, then **Pages**. Under Branch pick `main` and `/ (root)`, then **Save**.
4. After a minute or two the page is at `https://YOUR-NAME.github.io/dynasty-live/`.

Anyone with that address can open it. It only shows what Sleeper already makes public: league, manager names, rosters and scores.

**Prefer Vercel?** Import the same repository at vercel.com, choose "Other" as the framework, and leave the build settings empty.

## Optional: record scores when nobody has the page open

The page records a snapshot whenever a score changes, but only while it is open, and only in that browser. To record during every game:

1. In your repository choose **Add file**, then **Create new file**, and name it `.github/workflows/record.yml`.
2. Paste in the contents of `optional-recorder/record.yml` and commit.

GitHub then saves real scores to a branch called `live-data` roughly every 10 minutes during games. GitHub can run these late. On GitHub Pages the charts find them on their own. On Vercel, set `recorderUrl` in `js/config.js` to `https://raw.githubusercontent.com/YOUR-NAME/dynasty-live/live-data`.

## How often it updates

| When | How often it asks Sleeper |
|---|---|
| Games on, or a score changed in the last 15 minutes | every 15 seconds |
| Within 30 minutes of a usual kickoff time | every minute |
| Any other time | every 5 minutes |
| Tab in the background during games | every minute |
| Sleeper isn't answering | 15, 30, 60, then 120 seconds apart |

Sleeper marks its scores as reusable for up to a minute, so a new score can still take a minute or so to reach any app that uses this feed.

"Games on" comes from usual NFL days and times (`js/windows.js`), because Sleeper's public feed has no schedule. A rare odd kickoff is caught by the 5-minute check, which switches the page to 15 seconds once a score moves.

## What is real, and what is missing

- Every point on the page comes from Sleeper, with your league's scoring already applied. Nothing is estimated.
- Projections, game clocks, play-by-play and win probability say "not available" until a source is connected.
- `0.00` can mean a player hasn't played yet. Sleeper doesn't say which.
- If Sleeper stops answering, the last real scores stay up with their time and a warning.

## Files

| File | Job |
|---|---|
| `js/config.js` | League number, your team, and timings |
| `js/sleeper.js` | Talks to Sleeper: timeouts, retries, caching (player list kept 24 hours) |
| `js/engine.js` | Decides when to ask, spots changes, records snapshots |
| `js/compute.js` | Rankings, all-play and lineup math |
| `js/providers.js` | Where to connect clocks, plays, projections and win probability |
| `js/store.js` | Saves data in the browser |
| `js/app.js`, `js/chart.js`, `js/art.js`, `style.css` | What you see |

For developers: `npm test` runs the tests and `npm start` opens it at localhost:8080. Opening `index.html` by double-clicking won't work, because browsers block modules loaded that way.
