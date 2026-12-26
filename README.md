# Dynasty Dashboard

The public website for the Phi Psi Sports Guys dynasty league: https://alexkruso322.github.io/dynasty-live/

- **The dashboard** (`index.html`) has every tab. Scores, lineups, stat lines, projections and game clocks refresh on their own while the page is open. Rosters, values, rankings and news change when the site is updated.
- **Live scoring** (`live/`) is a lighter page with score history, weekly rankings and all-play records.

Trade ideas, rankings and mock drafts made on the site are saved only in that visitor's browser.

## Where live numbers come from

| What | Source | How often |
|---|---|---|
| Fantasy points and lineups | Sleeper | 15 seconds during games, 5 minutes otherwise |
| Stat lines | Sleeper | 1 minute during games |
| Game clocks and NFL scores | ESPN | 30 seconds during games |
| Projections | Sleeper | 15 minutes |

Nothing is made up. If a source stops answering, the last real numbers stay up and the badge in the header says so.

## Updating the site

The site is built from a private dashboard. `tools/build.py` copies it here, leaves out private things (player photos, personal plans and rankings, league money, some ranking lists, news text beyond headlines), checks that nothing private slipped through, and writes nothing if a check fails.

    python3 -I tools/build.py --page <dashboard files> --db <database export> --ids <player list> --private <private.json> --out .
    npm test

- `<dashboard files>`: the dashboard's `index.html`, `logos.js`, `nflx.js`, `adv.json`, `rookie-hist.json`, `ages.js`, `cstats-extra.js`, `nfladv.js`
- `<database export>`: one JSON file, `{ collection: { document: data } }`
- `<player list>`: made with `node tools/players.mjs <api.sleeper.app/v1/players/nfl> <output>`
- `<private.json>`: `{ "replace": [[old, new]], "ban": [words] }`. Keep it out of this repository.

Then commit and push to `main`. GitHub shows the new version in a minute or two.

## Files

| File | Job |
|---|---|
| `site.js` | Loads `data/` for the dashboard and saves a visitor's own changes in their browser |
| `live.js`, `live-data.js` | Live scores: when to ask, and turning answers into what the dashboard draws |
| `site.css` | The live badge and score highlights |
| `live/js/` | Shared Sleeper client and timing (settings in `config.js`), plus the live scoring page |
| `optional-recorder/record.yml` | Optional: copy to `.github/workflows/record.yml` to record score history when nobody has the page open |

The page only works from a website address. To try it on a computer, run `npm start` and open localhost:8080.
