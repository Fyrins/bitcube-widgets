# Halving

How many blocks until the subsidy halves again?

![Halving demo](demo.gif)

## What it shows

- The **blocks left** before the next halving.
- A bar for how far the current era (210,000 blocks) has run.
- The time left at ten minutes a block.
- The subsidy after the halving, and the share of the 21 million already mined.

## Gestures and lights

- No gesture. The page updates every minute.

## Settings

- None.

## Data it reads

- `block_height`. No web source.

## The demo

Six block heights, from today to the halving at 1,050,000 and the block after. Each frame is the real widget, rendered with the height in its caption.

To rebuild it: `uv run --with pillow python tools/demos.py halving`.

## Known limits

- The height comes from the pool's job, so the widget is only right on a Bitcoin pool. On a Bitcoin Cash or eCash pool the figures would be wrong.
- The time left is an estimate at ten minutes a block, not a date.
- Not yet tried on a real Bitcube: everything was checked in Widget Studio's simulator.

## Files

| File | What it is |
|---|---|
| `halving.bcs` | the script, in Bitcube Script |
| `design.json` | the rest of the design: settings, sources, lights |
| `halving.widget.json` | the assembled design, to open in [Widget Studio](https://studio.powermining.io) |
| `halving.bcw` | the package to upload on the Bitcube (Settings, Widgets) |
| `preview.png` | the page as the Bitcube draws it |
| `demo.gif` | the demo above |
