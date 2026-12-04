# Pomodoro

A focus timer on your desk while the cube mines.

![Pomodoro demo](demo.gif)

## What it shows

- The **time left**, large, and a dial of 270 degrees, open at the bottom, that empties.
- The current phase in a pill: Focus in green, Break in orange, Paused in grey.
- How many focus phases you have finished, and **how many hashes the Bitcube tried while you focused** ("1 done, 36.7T hashes").

## Gestures and lights

- **Tap**: starts, pauses, resumes.
- **Paused, tap Reset**: starts over.
- **End of a focus**: the lights pulse green and the break starts by itself.
- **End of a break**: the lights pulse orange and the timer waits for the next tap.

## Settings

- **Focus (minutes)**: 25 by default, 1 to 120.
- **Break (minutes)**: 5 by default, 1 to 60.

## Data it reads

- The Bitcube's clock, and `hashrate_hs` for the hash count. No web source.

## The demo

The timer ready, started, 5 then 8 minutes in, paused, then a whole cycle with both durations set to 1 minute. Each frame is the real widget; only the durations of the last three are shortened.

To rebuild it: `uv run --with pillow python tools/demos.py pomodoro`.

## Known limits

- The page is redrawn every second while the timer runs (a draw is estimated at 60 ms).
- The hash count adds the hashrate of the moment at each second of a running focus: an estimate, not a count of real work.
- The count of finished phases restarts when the widget reloads or a setting changes.
- The simulator stops at 500 ticks, so a full 25-minute cycle could not be simulated, only the one-minute cycle.
- Not yet tried on a real Bitcube: everything was checked in Widget Studio's simulator.

## Files

| File | What it is |
|---|---|
| `pomodoro.bcs` | the script, in Bitcube Script |
| `design.json` | the rest of the design: settings, sources, lights |
| `pomodoro.widget.json` | the assembled design, to open in [Widget Studio](https://studio.powermining.io) |
| `pomodoro.bcw` | the package to upload on the Bitcube (Settings, Widgets) |
| `preview.png` | the page as the Bitcube draws it |
| `demo.gif` | the demo above |
