# Power cost

What the Bitcube's electricity costs, and what it buys.

![Power cost demo](demo.gif)

## What it shows

- The **cost per day** at the price per kWh you set.
- The measured power and the energy used per day.
- The cost per month (30.44 days) and per year (365.25 days).
- The odds of a block today, to set against the cost.

## Gestures and lights

- No gesture. The page follows the miner's power every 30 seconds.

## Settings

- **Price per kWh**: what you pay for one kWh, taxes included (0.25 by default).
- **Currency**: the text shown after the amounts (`EUR` by default). The Bitcube's fonts have no euro sign.

## Data it reads

- `power_w`, `hashrate_hs`, `network_difficulty`. No web source.

## The demo

Three power levels, then two different price settings, then the miner stopped. Each frame is the real widget, rendered with the values in its caption.

To rebuild it: `uv run --with pillow python tools/demos.py power_cost`.

## Known limits

- The cost projects the current power draw; it is not energy metered over time.
- Typing a decimal price in the Bitcube's settings form has not been tried.
- Not yet tried on a real Bitcube: everything was checked in Widget Studio's simulator.

## Files

| File | What it is |
|---|---|
| `power_cost.bcs` | the script, in Bitcube Script |
| `design.json` | the rest of the design: settings, sources, lights |
| `power_cost.widget.json` | the assembled design, to open in [Widget Studio](https://studio.powermining.io) |
| `power_cost.bcw` | the package to upload on the Bitcube (Settings, Widgets) |
| `preview.png` | the page as the Bitcube draws it |
| `demo.gif` | the demo above |
