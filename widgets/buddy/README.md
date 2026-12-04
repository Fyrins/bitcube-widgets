# Buddy

A small face that lives on the Bitcube and reacts to what the miner does.

![Buddy demo](demo.gif)

## What it shows

A pair of eyes, and one line saying why they look that way. Buddy has no mouth: everything it feels shows in the shape of its eyes. By priority:

- **Loved** (4 seconds after a tap): eyes arched and squeezing, pink cheeks, hearts rising, and the count of pets.
- **Block found** (10 minutes): eyes shut in a joyful ^ ^, falling confetti, and it jumps. "WE FOUND A BLOCK!".
- **Asleep**: the miner is not hashing. Eyes shut in a curve that rises and falls, and "z z Z" rising one after the other.
- **Too hot**: the chip is above the temperature you set. Eyes squeezed shut, then worn out under drooping lids, with pink cheeks and blue drops of sweat running down.
- **Too cold**: the chip is below the temperature you set. Pupils shrunk to a dot, lower lids pushed up, it shivers from side to side under falling snowflakes.
- **Excited** (1 minute): the session's best share just improved. Wide eyes with a sparkle, a bounce, and lines of surprise.
- **Bored**: nobody has tapped it and no best share has come for the time you set (three hours by default). Heavy lids, a look to the side, eyes rolled up, then nearly shut.
- **Happy**: the rest of the time, with how long the miner has been running ("Happy for 2h 15m"). It blinks every six seconds, looks up, down, left and right in turn, and smiles with its eyes one second in four.

## Gestures and lights

- **Tap**: a pet. The lights pulse pink once.
- **New best share**: the lights pulse orange.
- **Block found**: the lights flash gold and green.

## Settings

- **Too hot above (C)**: 70 by default, 40 to 100.
- **Too cold below (C)**: 25 by default, 0 to 60. 0 turns it off.
- **Bored after (hours)**: 3 by default, 0 to 48. 0 means never.
- **Animation step (seconds)**: 1 by default, 1 to 60. The seconds between two frames of the animation. A higher number is calmer and redraws the screen less often; above 1, Buddy no longer blinks.

## Data it reads

- `hashrate_hs`, `uptime_s`, `temp_asic_c`, `best_diff_session`, `blocks_found`, and the Bitcube's clock. No web source.

## The demo

Eight moods in 26 frames, several for each mood, to show them move. The asleep, happy, four looking, blinking, loved and too-hot frames are the real widget, rendered with the values in the caption. **Eight frames (the two best-share frames, the two block frames, the four bored frames) use a modified script**, because the simulator keeps the miner's values fixed: the best share and the block are made to change after three seconds, and the three hours of boredom are cut to six seconds.

To rebuild it: `uv run --with pillow python tools/demos.py buddy`.

## Known limits

- The 25 C cold default is a guess too. A chip that is hashing may never get that cold, in which case Buddy never shivers.
- The 70 C default is a guess: the Bitcube's normal chip temperature is not known to me. Set it after watching your own for a day.
- At the default step the face is redrawn every second (a draw is estimated under 100 ms).
- Moods and the pet count are not saved: they restart when the widget reloads or the setting changes.
- A blink lasts a whole second, the shortest step the Bitcube allows. It may feel slow on the real screen.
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
