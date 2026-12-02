# Pomodoro

Un minuteur de concentration sur le bureau, pendant que le cube mine.

![Démonstration de Pomodoro](demo.gif)

## Ce qu'il affiche

- Le **temps restant**, en grand, et un anneau qui se vide.
- La phase en cours : Focus en vert, Break en orange.
- Le nombre de phases de concentration terminées.

## Gestes et lumières

- **Tap** : démarre, met en pause, reprend.
- **En pause, tap sur Reset** : repart de zéro.
- **Fin du focus** : les LED pulsent en vert et la pause démarre toute seule.
- **Fin de la pause** : les LED pulsent en orange et le minuteur attend le prochain tap.

## Réglages

- **Focus (minutes)** : 25 par défaut, de 1 à 120.
- **Break (minutes)** : 5 par défaut, de 1 à 60.

## Données utilisées

- L'horloge du Bitcube. Aucune valeur de minage, aucune source web.

## La démonstration

Le minuteur prêt, lancé, à 5 puis 8 minutes, en pause, puis un cycle complet avec les deux durées réglées sur 1 minute. Chaque image est le vrai widget ; seules les durées des trois dernières sont raccourcies.

Pour la refaire : `uv run --with pillow python tools/demos.py pomodoro`.

## Limites connues

- La page est redessinée chaque seconde pendant que le minuteur tourne (dessin estimé à 60 ms).
- Le compteur de phases repart de zéro si le widget est rechargé ou si un réglage change.
- Le simulateur s'arrête à 500 ticks : un cycle de 25 minutes n'a pas pu être simulé en entier, seulement le cycle d'une minute.
- Aucun essai sur un vrai Bitcube : tout a été vérifié dans le simulateur de Widget Studio.

## Fichiers

| Fichier | Rôle |
|---|---|
| `pomodoro.bcs` | le script, en Bitcube Script |
| `design.json` | le reste du design : réglages, sources, lumières |
| `pomodoro.widget.json` | le design assemblé, à ouvrir dans [Widget Studio](https://studio.powermining.io) |
| `pomodoro.bcw` | le paquet à téléverser sur le Bitcube (Settings, Widgets) |
| `preview.png` | la page telle que le Bitcube la dessine |
| `demo.gif` | la démonstration ci-dessus |
