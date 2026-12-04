# Luck

Is this session luckier than most?

![Luck demo](demo.gif)

## What it shows

- The **share of sessions of the same length that do worse** than yours, from 0 to 99%.
- A pill under it: "Better than most" in green when the session beats the median, "Worse than most" in red below it.
- Two cards: your best share this session, and the typical best share by now at your hashrate.

## Gestures and lights

- No gesture. The page updates every 30 seconds.

## Settings

- None.

## Data it reads

- `hashrate_hs`, `uptime_s`, `best_diff_session`. No web source.

## The maths

After `n` hashes, the best share stays below a difficulty `d` with probability `exp(-n / (d x 2^32))`. The median best share is therefore `n / (2^32 x ln 2)`, and a session `k` times better than the median beats `2^(-1/k)` of all sessions.

Example: 612 GH/s for 24 hours gives a typical best share of 17.8M. With 420M, the session beats 97% of sessions.

## The demo

A day of mining in six steps: luck drops as time passes without a better share, then jumps with a big one. Each frame is the real widget, rendered with the uptime and share in its caption.

To rebuild it: `uv run --with pillow python tools/demos.py luck`.

## Known limits

- The maths uses the current hashrate for the whole session. After a change of mining mode the result is off until the next restart.
- It assumes "session" means "since the Bitcube started", which the documentation does not state.
- Past luck says nothing about what comes next.
- Not yet tried on a real Bitcube: everything was checked in Widget Studio's simulator.

## Files

| File | What it is |
|---|---|
| `luck.bcs` | the script, in Bitcube Script |
| `design.json` | the rest of the design: settings, sources, lights |
| `luck.widget.json` | the assembled design, to open in [Widget Studio](https://studio.powermining.io) |
| `luck.bcw` | the package to upload on the Bitcube (Settings, Widgets) |
| `preview.png` | the page as the Bitcube draws it |
| `demo.gif` | the demo above |
