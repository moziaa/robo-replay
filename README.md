# RoboReplay

**Predict → run → reflect → change one thing.** An offline robotics practice notebook for coaches, curious builders, and family experiments.

Compare code or attachment variants within each custom mission. See success counts, median duration for all attempts, median duration for successful attempts, and students' predictions and observations together. A fast failed attempt should not look like a successful speed improvement.

## Try it

Python 3.9+; no packages, accounts, network calls, or installation needed.

```sh
python3 robo_replay.py example.json
python3 robo_replay.py example.json > practice-review.md
python3 robo_replay.py example.json --json
python3 -m unittest -v
```

Copy `example.json` to a private folder outside this repository. Replace its fictional runs with your experiments. Every run needs a unique `id`, `mission`, `variant`, `prediction`, `observation`, positive finite `seconds` up to 86400 (24 hours), and boolean `success`. Keep `schema_version` at the integer 1 (not `true`, `1.0`, or a string). The 24-hour limit catches implausible practice durations and prevents numerical overflow in timing summaries. Set a consistent success criterion before testing. Record duration manually with your own stopwatch. Empty notebooks, duplicate IDs, invalid times, and missing fields produce an explanatory error and exit code 2.

The tool only reads the notebook; it never rewrites it. Shell `>` overwrites an existing report, so choose a new filename when retaining history. Reports and JSON exports include your notes: review them before sharing. No real student information is included in the sample.

## A 15-minute coaching activity

1. Choose a small custom mission, such as delivering a foam cube.
2. Predict what one attachment or code change will do.
3. Run several trials of each version under comparable conditions.
4. Record unsuccessful attempts too, including what happened.
5. Compare counts and timing; explain tradeoffs and pick the next experiment.

The sample has only two trials per version. Its 50% versus 100% success rates are observations of that tiny sample, not evidence that one design is reliably better. Mission and variant labels are grouped exactly as entered. Different start conditions, batteries, operators, and difficulty can make comparisons misleading. There is no automatic winner ranking or statistical significance claim.

## Scope and next steps

The project includes a command-line comparison tool and an offline visual notebook with run entry, a stopwatch, browser storage, and JSON export. Route sketching and side-by-side replay remain planned. It does not connect to or control a robot. It uses generic practice missions, has no official season scoring, and is not affiliated with or endorsed by FIRST or LEGO.

Original project; MIT licensed. Keep improvements dependency-free and add regression tests for validation and comparison changes.

## Visual practice notebook

Open `notebook.html` in your browser, or serve this directory with `python3 -m http.server 8765 --bind 127.0.0.1` and visit `http://127.0.0.1:8765/notebook.html`. Enter a mission, version, and prediction before running. Start/stop the timer (or enter seconds manually), record the outcome, then save. The timer measures elapsed time, including time spent in other tabs; it is not a hardware timing instrument.

Runs stay in this browser when local storage is available. Export regularly: clearing browser data, changing the browser or origin, and private browsing can lose access to saved runs. Storage failures are shown explicitly. Existing unreadable storage is not overwritten. JSON includes notes: review before sharing. The export preview can be copied into `notebook.json` if downloads are unavailable. It uses the same schema as the Python CLI. No data is sent to a server, and no external assets or packages are used.

### Compare in the browser

The notebook shows success counts, success rates, and median times for each mission/version pair immediately after saving. Successful-attempt medians exclude failed attempts; a version with no successes says so explicitly. Match mission names and success criteria when comparing. Small samples do not establish that a design is better. No saved data is modified by these summaries.

Run the browser comparison regression checks with `node test_notebook.cjs` (Node.js required for this check only).

### Restore a backup

Expand **Restore a JSON backup**, paste the contents of an exported notebook JSON file, and choose **Merge backup**. It adds new runs, skips identical existing IDs and rejects the whole import if an ID conflicts, IDs repeat within the backup, or any run is invalid. Existing runs are never replaced. Imports are limited to 2 million characters and 10,000 incoming runs. Only documented run fields are retained for new runs.

A storage write must succeed before imported runs appear. If browser storage is blocked, full or unreadable, the import leaves current runs unchanged and shows an error. Keep the original backup file. This release accepts pasted JSON; a file picker is not included.

## Coach-led experiment challenge cards

Three original, season-independent cards help a team plan a one-variable experiment: straight-drive speed, turn repeatability and a passive attachment guide.

```sh
python3 challenge_cards.py straight-drive
python3 challenge_cards.py turn-repeatability --pairs 4
python3 challenge_cards.py attachment-guide --pairs 3 --json
```

Each card includes a prediction, fixed controls, measurement guidance, a blank observation table and a reflection. Each pair contains one A and one B trial; pair order alternates AB/BA. `--pairs` accepts 2–10 (default 3). This balances counts and reduces a fixed order effect; it does not eliminate drift or prove causality. Record misses and interruptions, and compare variation as well as typical results. A coach chooses settings and supervises practice.

Cards are planning worksheets, not fabricated trial data. They do not connect to a robot or import directly into the notebook. Record actual runs in the notebook separately, using clear version labels. Print text from your editor; physical printing and pagination are not verified. No season-specific scoring rules are assumed.
