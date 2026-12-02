# Halving

Combien de blocs avant la prochaine division de la subvention ?

![Démonstration de Halving](demo.gif)

## Ce qu'il affiche

- Le **nombre de blocs restants** avant le prochain halving.
- Une barre d'avancement de l'ère en cours (210 000 blocs).
- Le délai estimé à dix minutes par bloc.
- La subvention après le halving, et la part des 21 millions déjà émise.

## Gestes et lumières

- Aucun geste. La page se met à jour toutes les minutes.

## Réglages

- Aucun.

## Données utilisées

- `block_height`. Aucune source web.

## La démonstration

Six hauteurs de bloc, de l'état actuel jusqu'au passage du halving à 1 050 000. Chaque image est le vrai widget, rendu avec la hauteur indiquée.

Pour la refaire : `uv run --with pillow python tools/demos.py halving`.

## Limites connues

- La hauteur vient du travail envoyé par le pool : le widget n'est juste que sur un pool Bitcoin. Sur un pool Bitcoin Cash ou eCash, les chiffres seraient faux.
- Le délai est une estimation à dix minutes par bloc, pas une date.
- Aucun essai sur un vrai Bitcube : tout a été vérifié dans le simulateur de Widget Studio.

## Fichiers

| Fichier | Rôle |
|---|---|
| `halving.bcs` | le script, en Bitcube Script |
| `design.json` | le reste du design : réglages, sources, lumières |
| `halving.widget.json` | le design assemblé, à ouvrir dans [Widget Studio](https://studio.powermining.io) |
| `halving.bcw` | le paquet à téléverser sur le Bitcube (Settings, Widgets) |
| `preview.png` | la page telle que le Bitcube la dessine |
| `demo.gif` | la démonstration ci-dessus |
