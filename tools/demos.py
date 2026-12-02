#!/usr/bin/env python3
"""Fabrique widgets/<id>/demo.gif : la page de chaque widget à des instants ou états successifs.

  tools/demos.py            # tous
  tools/demos.py luck       # un seul

Le simulateur garde les valeurs du mineur fixes pendant un rendu. Une image = un rendu, avec les
valeurs du mineur, les réglages, les réponses des sources ou les gestes de cette étape. Seul
« almost » a besoin d'une variante du script (son record dépend d'un changement de valeur).
"""
import copy, json, pathlib, subprocess, sys, tempfile, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TAP = {"type": "tap", "x": 160, "y": 150}

def almost_session(d):
    """Remplace les deux lectures du meilleur share par une session simulée (un share toutes les 40 s)."""
    s = d["script"]
    assert s.count("device.best_diff_lifetime") == 2 and s.count("device.best_diff_session") == 2
    s = s.replace("device.best_diff_lifetime", "sim_life").replace("device.best_diff_session", "sim_sess")
    s = s.replace("var record_ticks: num = 0;", "var record_ticks: num = 0;\nvar n: num = 0;\n"
                  "var sim_sess: num = 500000000;\nvar sim_life: num = 91000000000;")
    s = s.replace("on tick {\n", "on tick {\n  n += 1;\n  if n % 4 == 0 { sim_sess = sim_sess * 1.6; }\n"
                  "  if sim_sess > sim_life { sim_life = sim_sess; }\n", 1)
    d["script"] = s

H = time.gmtime().tm_hour  # le simulateur est à l'heure UTC : plages creuses posées par rapport à maintenant

def settings(**values):
    return lambda d: d["preview"]["values"].update(values)

def new_solo_block(d):
    """Solo CK vient de trouver un bloc, trois minutes plus tôt."""
    blocks = json.loads(d["samples"]["ck"])
    blocks.insert(0, {"height": 978650, "timestamp": int(time.time()) - 180, "extras": {"reward": 314120000}})
    d["samples"]["ck"] = json.dumps(blocks)

def meeting(minutes_from_now, title, place=""):
    """Un calendrier avec une journée entière (ignorée par le widget) et une réunion placée par rapport à maintenant."""
    def change(d):
        z = lambda t: time.strftime("%Y%m%dT%H%M%SZ", time.gmtime(t))
        start = time.time() + minutes_from_now * 60
        day = time.strftime("%Y%m%d", time.gmtime())
        d["samples"]["cal"] = "\r\n".join([
            "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//solo-miner.fr//Next up demo//EN",
            "BEGIN:VEVENT", "UID:allday", f"DTSTART;VALUE=DATE:{day}", "SUMMARY:Bank holiday", "END:VEVENT",
            "BEGIN:VEVENT", "UID:meeting", f"DTSTART:{z(start)}", f"DTEND:{z(start + 1800)}", f"SUMMARY:{title}",
            *([f"LOCATION:{place}"] if place else []), "END:VEVENT", "END:VCALENDAR", ""])
    return change

def swap(old, new):
    """Remplace un fragment du script, pour provoquer un événement que le simulateur ne produit pas."""
    def change(d):
        assert old in d["script"], old
        d["script"] = d["script"].replace(old, new)
    return change

def no_answer(d):
    d["samples"] = {}

# (légende, transformation du design ou None, arguments de render)
DEMOS = {
    "almost": [(f"simulated session: {t} s", almost_session, {"seconds": t, "gestures": [TAP]})
               for t in (5, 85, 165, 245, 325, 405, 445, 485, 525, 565)],
    "power_cost": [
        ("eco mode: 9 W", None, {"seconds": 35, "device": {"power_w": 9}}),
        ("normal mode: 14.8 W", None, {"seconds": 35}),
        ("turbo mode: 22 W", None, {"seconds": 35, "device": {"power_w": 22}}),
        ("setting: 0.40 EUR per kWh", settings(price=0.40), {"seconds": 35}),
        ("setting: 0.16 USD per kWh", settings(price=0.16, currency="USD"), {"seconds": 35}),
        ("off-peak set: 0.20 for 8 h, peak price now", settings(price_off=0.20, off_start=(H + 2) % 24, off_end=(H + 10) % 24), {"seconds": 35}),
        ("the same, off-peak price now", settings(price_off=0.20, off_start=(H - 1) % 24, off_end=(H + 7) % 24), {"seconds": 35}),
        ("miner stopped", None, {"seconds": 35, "device": {"power_w": 0}}),
    ],
    "luck": [
        ("just started", None, {"seconds": 35, "device": {"uptime_s": 20, "best_diff_session": 0}}),
        ("after 10 min", None, {"seconds": 35, "device": {"uptime_s": 600, "best_diff_session": 60000}}),
        ("after 1 h", None, {"seconds": 35, "device": {"uptime_s": 3600, "best_diff_session": 1200000}}),
        ("after 6 h, nothing better", None, {"seconds": 35, "device": {"uptime_s": 21600, "best_diff_session": 1200000}}),
        ("after 12 h, a big share", None, {"seconds": 35, "device": {"uptime_s": 43200, "best_diff_session": 95000000}}),
        ("after 24 h", None, {"seconds": 35, "device": {"uptime_s": 86400, "best_diff_session": 420000000}}),
    ],
    "halving": [(f"block {h:,}", None, {"seconds": 65, "device": {"block_height": h}})
                for h in (925480, 1000000, 1040000, 1049000, 1049999, 1050000)],
    "pomodoro": [
        ("ready", None, {"seconds": 3}),
        ("a tap: running", None, {"seconds": 11, "gestures": [TAP]}),
        ("5 minutes later", None, {"seconds": 301, "gestures": [TAP]}),
        # le simulateur s'arrête à 500 ticks : avec un tick par seconde, pas d'image au-delà de 500 s
        ("8 minutes later", None, {"seconds": 481, "gestures": [TAP]}),
        ("a tap: paused", None, {"seconds": 20, "gestures": [TAP, TAP]}),
        ("demo set to 1 min: running", settings(focus=1, rest=1), {"seconds": 31, "gestures": [TAP]}),
        ("focus over: the break starts", settings(focus=1, rest=1), {"seconds": 71, "gestures": [TAP]}),
        ("break over: ready for the next", settings(focus=1, rest=1), {"seconds": 131, "gestures": [TAP]}),
    ],
    "buddy": [
        ("miner stopped: asleep", None, {"seconds": 11, "device": {"hashrate_hs": 0}}),
        ("miner stopped: asleep", None, {"seconds": 8, "device": {"hashrate_hs": 0}}),
        ("miner stopped: asleep", None, {"seconds": 9, "device": {"hashrate_hs": 0}}),
        ("miner stopped: asleep", None, {"seconds": 10, "device": {"hashrate_hs": 0}}),
        ("mining: happy", None, {"seconds": 9}),
        ("mining: happy", None, {"seconds": 10}),
        ("it looks down", None, {"seconds": 4}),
        ("it looks up", None, {"seconds": 13}),
        ("it looks right", None, {"seconds": 20}),
        ("it looks left", None, {"seconds": 28}),
        ("it blinks", None, {"seconds": 5}),
        ("a tap: it likes that", None, {"seconds": 1, "gestures": [TAP]}),
        ("a tap: it likes that", None, {"seconds": 2, "gestures": [TAP]}),
        ("a tap: it likes that", None, {"seconds": 3, "gestures": [TAP]}),
        ("new best share (simulated)", swap("device.best_diff_session", "(n > 3 ? 2400000 : 1200000)"), {"seconds": 9}),
        ("new best share (simulated)", swap("device.best_diff_session", "(n > 3 ? 2400000 : 1200000)"), {"seconds": 10}),
        ("chip at 74 C: too hot", None, {"seconds": 9, "device": {"temp_asic_c": 74}}),
        ("chip at 74 C: too hot", None, {"seconds": 10, "device": {"temp_asic_c": 74}}),
        ("chip at 12 C: too cold", None, {"seconds": 9, "device": {"temp_asic_c": 12}}),
        ("chip at 12 C: too cold", None, {"seconds": 10, "device": {"temp_asic_c": 12}}),
        ("3 hours alone (shortened): bored", swap("kBored_s = 10800", "kBored_s = 5"), {"seconds": 11}),
        ("3 hours alone (shortened): bored", swap("kBored_s = 10800", "kBored_s = 5"), {"seconds": 8}),
        ("3 hours alone (shortened): bored", swap("kBored_s = 10800", "kBored_s = 5"), {"seconds": 9}),
        ("3 hours alone (shortened): bored", swap("kBored_s = 10800", "kBored_s = 5"), {"seconds": 10}),
        ("a block (simulated)", swap("device.blocks_found", "(n > 3 ? 1 : 0)"), {"seconds": 9}),
        ("a block (simulated)", swap("device.blocks_found", "(n > 3 ? 1 : 0)"), {"seconds": 10}),
    ],
    "next_up": [
        ("an empty calendar", None, {"seconds": 35}),
        ("a meeting in 3 hours", meeting(180, "Design review", "Room 4"), {"seconds": 35}),
        ("25 minutes to go", meeting(25, "Client call"), {"seconds": 35}),
        ("8 minutes: the lights warn", meeting(8, "Client call"), {"seconds": 35}),
        ("2 minutes to go", meeting(2, "Client call"), {"seconds": 35}),
        ("it starts: the lights again", meeting(-1, "Client call"), {"seconds": 35}),
    ],
    "solo_blocks": [
        ("waiting for mempool.space", no_answer, {"seconds": 70, "device": {"block_height": 978600}}),
        ("latest known solo block", None, {"seconds": 70, "device": {"block_height": 978600}}),
        ("50 blocks later", None, {"seconds": 70, "device": {"block_height": 978650}}),
        ("Solo CK finds a block", new_solo_block, {"seconds": 70, "device": {"block_height": 978651}}),
    ],
}

for wid, steps in DEMOS.items():
    if sys.argv[1:] and wid not in sys.argv[1:]:
        continue
    base = json.loads((ROOT / "widgets" / wid / f"{wid}.widget.json").read_text())
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for i, (caption, change, args) in enumerate(steps):
            design = copy.deepcopy(base)
            if change:
                change(design)
            (tmp / "d.json").write_text(json.dumps(design))
            # une source sans réponse laisse la page « waiting » ; il arrive aussi que le simulateur
            # rende cet état à tort, d'où les nouveaux essais
            want = "Page state: waiting" if change is no_answer else "Page state: ready"
            for attempt in range(4):
                out = subprocess.run([sys.executable, str(ROOT / "tools/studio.py"), "render", str(tmp / "d.json"),
                                      "--args", json.dumps({"dock": "dark", **args}), "--png", str(tmp / f"f_{i:02d}.png")],
                                     capture_output=True, text=True, check=True).stdout
                if want in out:
                    break
            else:
                sys.exit(f"{wid} / {caption} : état inattendu\n{out}")
        (tmp / "captions.txt").write_text("\n".join(c for c, _, _ in steps))
        subprocess.run([sys.executable, str(ROOT / "tools/timelapse.py"), str(tmp),
                        str(ROOT / "widgets" / wid / "demo.gif"), str(tmp / "captions.txt")], check=True)
