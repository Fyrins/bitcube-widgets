# Next up

Your next meeting, with a countdown and a light before it starts.

![Next up demo](demo.gif)

## What it shows

- The **next meeting** of the calendar you link: its start time, or the minutes left once it is under an hour away.
- Its title, and its place if the calendar gives one.
- A dial of 270 degrees, open at the bottom, that fills during the warning and is full while the meeting is on. The state shows in a pill above the time: "Starting soon" in orange, "Now" in green.
- Whole-day events are skipped: they need no alarm.

## Gestures and lights

- No gesture.
- **A few minutes before** (10 by default): the lights pulse orange, once per meeting.
- **When it starts**: the lights pulse green.

## Settings

- **Calendar link**: the calendar's private iCal address (it ends in `.ics`). Google Calendar: the calendar's settings, Secret address in iCal format. Apple and Outlook: publish or share the calendar and copy its link. Stored as a secret.
- **Warn me (minutes before)**: 10 by default, 1 to 60.

## Data it reads

- One iCal source, your calendar link, refreshed every 15 minutes. The Bitcube keeps the soonest four events not yet over.
- The Bitcube's clock. No mining value.

## How it differs from the built-in Agenda

Agenda lists the next four events and stays silent. Next up shows one meeting, counts down to it and uses the lights, so you notice without looking at the screen.

## The demo

An empty calendar, a meeting three hours away, then the same meeting at 25, 8 and 2 minutes, then started. Each frame is the real widget, rendered with a made-up calendar whose meeting is placed relative to the time of the render.

To rebuild it: `uv run --with pillow python tools/demos.py next_up`.

## Known limits

- The calendar is read every 15 minutes: a meeting added or moved less than 15 minutes ahead can be missed.
- The page updates every 30 seconds, so the lights can come up to 30 seconds late.
- With four whole-day events ahead of the next meeting, the meeting is hidden: the Bitcube keeps four events only.
- The lights have not been seen: the simulator's count of light patterns is unreliable.
- The time shown is the Bitcube's local time; time zones in real calendars have not been tried.
- `next_up.widget.json` ships with an empty calendar as its sample, so Widget Studio opens it on "Nothing coming up".
- Not yet tried on a real Bitcube: everything was checked in Widget Studio's simulator.

## Files

| File | What it is |
|---|---|
| `next_up.bcs` | the script, in Bitcube Script |
| `design.json` | the rest of the design: settings, sources, lights |
| `next_up.widget.json` | the assembled design, to open in [Widget Studio](https://studio.powermining.io) |
| `next_up.bcw` | the package to upload on the Bitcube (Settings, Widgets) |
| `preview.png` | the page as the Bitcube draws it |
| `demo.gif` | the demo above |
