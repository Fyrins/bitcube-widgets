# Buddy

A small face that lives on the Bitcube and reacts to what the miner does.

![Buddy demo](demo.gif)

## What it shows

A face, and one line saying why it looks that way. By priority:

- **Loved** (4 seconds after a tap): arched eyes, pink cheeks, and the count of pets.
- **Block found** (10 minutes): pulsing gold stars for eyes, a wide laugh, falling confetti, and it jumps. "WE FOUND A BLOCK!".
- **Asleep**: the miner is not hashing. Closed eyes and a "z z".
- **Too hot**: the chip is above the temperature you set. Eyes squeezed shut, pink cheeks, an open panting mouth with a deep red tongue, and sweat running down.
- **Excited** (1 minute): the session's best share just improved.
- **Bored**: nobody has tapped it and no best share has come for three hours. It looks away.
- **Happy**: the rest of the time, with the current hashrate.

It blinks every six seconds, looks left and right now and then, and breathes.

## Gestures and lights

- **Tap**: a pet. The lights pulse pink once.
- **New best share**: the lights pulse orange.
- **Block found**: the lights flash gold and green.

## Settings

- **Too hot above (C)**: 70 by default, 40 to 100.

## Data it reads

- `hashrate_hs`, `temp_asic_c`, `best_diff_session`, `blocks_found`, and the Bitcube's clock. No web source.

## The demo

Seven moods in eleven frames; too hot and block found get two frames each, to show them move. The asleep, happy, looking, blinking, loved and too-hot frames are the real widget, rendered with the values in the caption. **Four frames (best share, the two block frames, bored) use a modified script**, because the simulator keeps the miner's values fixed: the best share and the block are made to change after three seconds, and the three hours of boredom are cut to five seconds.

To rebuild it: `uv run --with pillow python tools/demos.py buddy`.

## Known limits

- The 70 C default is a guess: the Bitcube's normal chip temperature is not known to me. Set it after watching your own for a day.
- The page is redrawn every second (a draw is estimated under 100 ms).
- Moods and the pet count are not saved: they restart when the widget reloads or the setting changes.
- A blink lasts a whole second, the shortest step the Bitcube allows. It may feel slow on the real screen.
- On the light theme the too-hot colours swap: the cheeks come out red and the tongue pink. A widget cannot tell which theme is on.
- The lights have not been seen: the simulator's count of light patterns is unreliable.
- Not yet tried on a real Bitcube: everything was checked in Widget Studio's simulator.

## Files

| File | What it is |
|---|---|
| `buddy.bcs` | the script, in Bitcube Script |
| `design.json` | the rest of the design: settings, lights |
| `buddy.widget.json` | the assembled design, to open in [Widget Studio](https://studio.powermining.io) |
| `buddy.bcw` | the package to upload on the Bitcube (Settings, Widgets) |
| `preview.png` | the page as the Bitcube draws it |
| `demo.gif` | the demo above |
