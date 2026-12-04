# Bitcube widgets

Widgets for the Power Mining [Bitcube](https://powermining.io), the desktop Bitcoin miner with a round screen. Each widget draws one page of its carousel.

| Widget | In one line | Demo |
|---|---|---|
| [Almost](widgets/almost/) | How close did your best share come to a block? | ![Almost](widgets/almost/demo.gif) |
| [Power cost](widgets/power_cost/) | What the Bitcube's electricity costs, and what it buys. | ![Power cost](widgets/power_cost/demo.gif) |
| [Luck](widgets/luck/) | Is this session luckier than most? | ![Luck](widgets/luck/demo.gif) |
| [Halving](widgets/halving/) | How many blocks until the subsidy halves again? | ![Halving](widgets/halving/demo.gif) |
| [Pomodoro](widgets/pomodoro/) | A focus timer on your desk while the cube mines. | ![Pomodoro](widgets/pomodoro/demo.gif) |
| [Next up](widgets/next_up/) | Your next meeting, with a countdown and a light before it starts. | ![Next up](widgets/next_up/demo.gif) |
| [Buddy](widgets/buddy/) | A small face that lives on the Bitcube and reacts to what the miner does. | ![Buddy](widgets/buddy/demo.gif) |
| [Last solo block](widgets/solo_blocks/) | The latest Bitcoin block found by a solo miner. | ![Last solo block](widgets/solo_blocks/demo.gif) |

Each folder holds a README, an animated demo and the package ready to install.

## Install a widget

1. Download the widget's `.bcw` file.
2. Open the Bitcube's dashboard, then Settings, Widgets.
3. Upload the file.

## Status

Every widget passes the firmware verifier in Widget Studio and exports. **None has run on a real Bitcube yet.** Each README lists its widget's limits.

## Change a widget

The script lives in `widgets/<id>/<id>.bcs`, the rest of the design in `widgets/<id>/design.json`.

```bash
python3 tools/build.py luck                                   # assembles luck.widget.json
python3 tools/studio.py check  widgets/luck/luck.widget.json  # the firmware's verifier
python3 tools/studio.py render widgets/luck/luck.widget.json --png preview.png
python3 tools/studio.py export widgets/luck/luck.widget.json --dir widgets/luck
uv run --with pillow python tools/demos.py luck               # rebuilds demo.gif
```

`tools/studio.py` calls Widget Studio's MCP server (`https://studio.powermining.io/mcp`). The format and language reference comes from `python3 tools/studio.py reference language` (or `design_file`, `drawing`, `abi`, `examples`).

## License

MIT, see [LICENSE](LICENSE).
