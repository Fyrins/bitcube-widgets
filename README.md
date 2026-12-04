<p align="center">
  <img src=".github/banner.png" alt="Eight Bitcube screens with rounded corners: best share dial, halving countdown, luck, power cost, Buddy celebrating a block, a Pomodoro timer, the last solo block and the next meeting">
</p>

<h1 align="center">Bitcube widgets</h1>

<p align="center">Eight pages you can add to the screen of the Power Mining Bitcube.</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Fyrins/bitcube-widgets?label=license&color=green" alt="License: MIT"></a>
  <a href="https://github.com/Fyrins/bitcube-widgets/issues"><img src="https://img.shields.io/github/issues/Fyrins/bitcube-widgets?label=issues" alt="Open issues"></a>
</p>

The [Bitcube](https://powermining.io/products/bitcube) is a small Bitcoin miner with a 320 × 320 touchscreen, and the [Bitcube Pro](https://powermining.io/products/bitcube-pro), due in early 2027, shows the same pages at 2.4 TH/s. The firmware shows a carousel of pages, and owners can add their own as widgets. Each folder here is one widget: its script, its design, a demo and the `.bcw` package to upload.

<img src=".github/bitcube-pro.png" align="right" width="240" alt="The white Bitcube Pro from the front, its screen showing 2400 GH/s in Turbo mode">

Six of the eight widgets read only what the Bitcube already knows (hashrate, shares, network difficulty, temperature). They make no request outside your network.

- Requires: a Bitcube whose dashboard has Settings › Widgets
- License: MIT

<br clear="right">

## What it looks like

| Widget | What it answers | Demo |
|---|---|---|
| [Almost](widgets/almost/) | How many bits short of a block was your best share, ever or this session? | <img src="widgets/almost/demo.gif" width="200" alt="Almost: a dial fills as the best share gets closer to a block"> |
| [Halving](widgets/halving/) | How many blocks until the subsidy halves, and how much is already mined? | <img src="widgets/halving/demo.gif" width="200" alt="Halving: blocks to go and four cards"> |
| [Luck](widgets/luck/) | Is this session luckier than most sessions of the same length? | <img src="widgets/luck/demo.gif" width="200" alt="Luck: a percentage and a better or worse pill"> |
| [Power cost](widgets/power_cost/) | What the Bitcube's electricity costs a day, a month and a year, peak and off-peak. | <img src="widgets/power_cost/demo.gif" width="200" alt="Power cost: euros a day with month and year cards"> |
| [Buddy](widgets/buddy/) | A face that reacts to the miner: happy, bored, too hot, too cold, a block. | <img src="widgets/buddy/demo.gif" width="200" alt="Buddy: two eyes that change with the miner's state"> |
| [Pomodoro](widgets/pomodoro/) | A focus timer on your desk, tap to start and pause. | <img src="widgets/pomodoro/demo.gif" width="200" alt="Pomodoro: a green dial counts down 25 minutes"> |
| [Last solo block](widgets/solo_blocks/) | The latest block found on three solo pools, and how long ago. | <img src="widgets/solo_blocks/demo.gif" width="200" alt="Last solo block: block height, pool and reward"> |
| [Next up](widgets/next_up/) | Your next meeting from a calendar link, with a countdown and a light before it starts. | <img src="widgets/next_up/demo.gif" width="200" alt="Next up: minutes before the next meeting"> |

The demos are rendered by Widget Studio's simulator, which runs the firmware's own code. Each widget's README lists its settings and its limits.

## How it works

### The pages follow the firmware's own look

One large figure, secondary values in grey cards on a two-column grid, states in small pills, and dials open at the bottom like the hashrate page. Colour carries meaning only: the mining accent, green for focus or a good session, orange for a break or a warning. When you swipe through the carousel, these pages should be hard to tell apart from the built-in ones.

### Only two widgets go online

Last solo block asks mempool.space for the latest blocks of Solo CK, Public Pool and Braiins Solo, once a minute. Next up downloads the calendar link you give it; the firmware stores that link as a secret. Every other widget works from the miner's values and the clock, and keeps running without internet.

### A page redraws at most once a second

The firmware refuses a tick under one second and has no frame hook, so Buddy's animations and Pomodoro's countdown move in one-second steps. Only the corner lights run faster. Each widget's drawing stays under the time the firmware allows: Almost, the heaviest, takes about 120 ms on the Bitcube by the studio's estimate.

## Installing a widget

1. Download the widget's `.bcw` file from its folder.
2. Open the Bitcube's dashboard, then Settings › Widgets.
3. Upload the file, then fill in the settings the widget asks for, if any.

Every widget passes the firmware's verifier in Widget Studio and is checked in the studio's simulator, which runs the firmware's code. If one misbehaves on your Bitcube, open an issue with your firmware version.

## Development

The script lives in `widgets/<id>/<id>.bcs`, the rest of the design in `widgets/<id>/design.json`. `tools/build.py` joins them into the `<id>.widget.json` that Widget Studio reads.

```bash
python3 tools/build.py luck                                   # assembles luck.widget.json
python3 tools/studio.py check  widgets/luck/luck.widget.json  # the firmware's verifier
python3 tools/studio.py render widgets/luck/luck.widget.json --png preview.png
python3 tools/studio.py export widgets/luck/luck.widget.json --dir widgets/luck
uv run --with pillow python tools/demos.py luck               # rebuilds demo.gif
```

`tools/studio.py` calls Widget Studio's MCP server (`https://studio.powermining.io/mcp`). The format and language reference comes from `python3 tools/studio.py reference language` (or `design_file`, `drawing`, `abi`, `examples`).

## Contributing

Issues and pull requests are welcome. For a change to a widget, run `check` and rebuild its preview, demo and `.bcw` in the same pull request, so the folder stays installable.

## License

MIT, see [LICENSE](LICENSE). The Bitcube Pro photo belongs to [Power Mining](https://powermining.io) and is not covered by this licence.
