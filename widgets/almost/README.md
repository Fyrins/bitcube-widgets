# Almost

How close did your best share come to a block?

![Almost demo](demo.gif)

## What it shows

- The **bits of difficulty still missing** for your best share to be a block.
- The share against the network difficulty, in one line: "91.0G of 127T".
- A dial of 270 degrees, open at the bottom, over the last 24 bits: full at a block, empty at 24 bits short or more. Each bit gained moves it 11 degrees. It is drawn in the mining mode's accent colours, blending from start to end, with a graduation every 2 bits, like the Bitcube's own hashrate dial.
- A switch at the bottom, like the Bitcube's Quiet / Turbo one: "Ever" or "Session".

## Gestures and lights

- **Tap** on a side of the switch: shows that view. A tap anywhere else switches between the best share ever and this session's.
- **All-time best beaten**: the four corner lights pulse orange and a green "New record!" pill takes the title's place for a minute.

## Settings

- None.

## Data it reads

- `best_diff_lifetime`, `best_diff_session`, `network_difficulty`, `blocks_found`. No web source.

## The demo

A simulated ten-minute session, in the session view: the best share climbs every 40 seconds, the dial moves, then the session passes the all-time best. **The share values are made up**: the simulator keeps the miner's values fixed, so `tools/demos.py` replaces the two best-share reads with a simulated session. The rest of the script is the widget's own.

To rebuild it: `uv run --with pillow python tools/demos.py almost`.

## Known limits

- The dial is not a progress bar: mining has no memory, and a near miss does not bring the next block closer.
- It moves back when the network difficulty rises.
- Record detection has only run on simulated values. It requires the lifetime best to equal the session's best, so that a stored value loading at start does not flash the lights.
- Not yet tried on a real Bitcube: everything was checked in Widget Studio's simulator.

## Files

| File | What it is |
|---|---|
| `almost.bcs` | the script, in Bitcube Script |
| `design.json` | the rest of the design: settings, sources, lights |
| `almost.widget.json` | the assembled design, to open in [Widget Studio](https://studio.powermining.io) |
| `almost.bcw` | the package to upload on the Bitcube (Settings, Widgets) |
| `preview.png` | the page as the Bitcube draws it |
| `demo.gif` | the demo above |
