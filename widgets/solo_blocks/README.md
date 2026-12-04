# Last solo block

The latest Bitcoin block found by a solo miner.

![Last solo block demo](demo.gif)

## What it shows

- The **height of the latest block** found on a solo pool, and how long ago.
- The pool, in a pill: Solo CK, Public Pool or Braiins Solo.
- Two cards: the block's reward, and the blocks mined since.

## Gestures and lights

- No gesture.
- **New solo block**: the lights run a lap in gold.

## Settings

- None.

## Data it reads

- Three sources, `https://mempool.space/api/v1/mining/pool/<pool>/blocks`, refreshed every 15 minutes.
- `block_height`, to count the blocks since.

## The demo

Waiting for the first answer, the latest known block, the page 50 blocks later, then a new block found on Solo CK. The first three frames use real mempool.space answers from 2 December 2026, cut down to the fields the widget reads. **The new block in the last frame is made up.**

To rebuild it: `uv run --with pillow python tools/demos.py solo_blocks`.

## Known limits

- Solo CK's answer weighs about 190 KB (100 blocks) for three values read. It fits under the Bitcube's 256 KB limit but it is heavy: a small dedicated endpoint would be better.
- Only three pools are followed. A solo block found elsewhere does not show.
- Rendering was checked with samples, never with a real download from a Bitcube.
- The lights only watch for a new block once all three pools have answered; if one never does, they never play.
- Not yet tried on a real Bitcube: everything was checked in Widget Studio's simulator.

## Files

| File | What it is |
|---|---|
| `solo_blocks.bcs` | the script, in Bitcube Script |
| `design.json` | the rest of the design: settings, sources, lights |
| `solo_blocks.widget.json` | the assembled design, to open in [Widget Studio](https://studio.powermining.io) |
| `solo_blocks.bcw` | the package to upload on the Bitcube (Settings, Widgets) |
| `preview.png` | the page as the Bitcube draws it |
| `demo.gif` | the demo above |
