# Power cost

What the Bitcube's electricity costs, and what it buys.

![Power cost demo](demo.gif)

## What it shows

- The **cost per day** at the price per kWh you set. With an off-peak price, the day is split between the two prices by your off-peak hours.
- Which price runs now, in a pill that turns green during off-peak hours: "Off-peak now: 0.20 EUR per kWh".
- The energy used per day. The power itself is on the Bitcube's own Live stats page, so it is not repeated here.
- Two cards: the cost per month (30.44 days) and per year (365.25 days).
- The odds of a block today, to set against the cost, in one line under the cards.

## Gestures and lights

- No gesture. The page follows the miner's power every 30 seconds.

## Settings

- **Price per kWh (peak)**: what you pay for one kWh, taxes included (0.25 by default). The only price if you set no off-peak price.
- **Off-peak price per kWh**: 0 by default, which means one price all day.
- **Off-peak from / until (hour)**: 22 to 6 by default. The range may run past midnight; use 22.5 for 22:30.
- **Second range from / until (hour)**: for contracts with two off-peak ranges, such as 12 to 14 and 1 to 7. Leave both at 0 for a single range.
- **Currency**: the text shown after the amounts (`EUR` by default). The Bitcube's fonts have no euro sign.

## Data it reads

- `power_w`, `hashrate_hs`, `network_difficulty`, and the Bitcube's clock. No web source.

## The demo

Three power levels, two different price settings, an off-peak price seen in peak hours then in off-peak hours, then the miner stopped. Each frame is the real widget, rendered with the values in its caption.

To rebuild it: `uv run --with pillow python tools/demos.py power_cost`.

## Known limits

- The cost projects the current power draw; it is not energy metered over time.
- Off-peak hours follow the Bitcube's clock: if its time zone is wrong, so is "now". Contracts with different weekend or seasonal prices are not handled.
- Overlapping ranges are counted twice, up to 24 hours.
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
