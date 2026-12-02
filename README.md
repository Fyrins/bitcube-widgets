# Widgets Bitcube

Des widgets pour le [Bitcube](https://powermining.io) de Power Mining, le mineur Bitcoin de bureau à écran rond. Chaque widget dessine une page de son carrousel.

| Widget | En une phrase | Aperçu |
|---|---|---|
| [Almost](widgets/almost/) | À quelle distance d'un bloc ton meilleur share est-il passé ? | ![Almost](widgets/almost/preview.png) |
| [Power cost](widgets/power_cost/) | Ce que coûte l'électricité du Bitcube, et ce qu'elle achète. | ![Power cost](widgets/power_cost/preview.png) |
| [Luck](widgets/luck/) | Ta session a-t-elle plus de chance que la moyenne ? | ![Luck](widgets/luck/preview.png) |
| [Halving](widgets/halving/) | Combien de blocs avant la prochaine division de la subvention ? | ![Halving](widgets/halving/preview.png) |
| [Pomodoro](widgets/pomodoro/) | Un minuteur de concentration sur le bureau, pendant que le cube mine. | ![Pomodoro](widgets/pomodoro/preview.png) |
| [Last solo block](widgets/solo_blocks/) | Le dernier bloc Bitcoin trouvé par un mineur solo. | ![Last solo block](widgets/solo_blocks/preview.png) |

Chaque dossier contient un README, une démonstration animée et le paquet prêt à installer.

## Installer un widget

1. Télécharger le fichier `.bcw` du widget.
2. Ouvrir le tableau de bord du Bitcube, puis Settings, Widgets.
3. Téléverser le fichier.

## État

Tous les widgets passent le vérificateur du firmware de Widget Studio et s'exportent. **Aucun n'a encore tourné sur un vrai Bitcube.** Les limites de chacun sont dans son README.

## Modifier un widget

Le script vit dans `widgets/<id>/<id>.bcs`, le reste du design dans `widgets/<id>/design.json`.

```bash
python3 tools/build.py luck                                   # assemble luck.widget.json
python3 tools/studio.py check  widgets/luck/luck.widget.json  # vérificateur du firmware
python3 tools/studio.py render widgets/luck/luck.widget.json --png apercu.png
python3 tools/studio.py export widgets/luck/luck.widget.json --dir widgets/luck
uv run --with pillow python tools/demos.py luck               # refait demo.gif
```

`tools/studio.py` appelle le serveur MCP de Widget Studio (`https://studio.powermining.io/mcp`). La documentation du format et du langage s'obtient avec `python3 tools/studio.py reference language` (ou `design_file`, `drawing`, `abi`, `examples`).
