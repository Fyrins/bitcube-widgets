# Almost

À quelle distance d'un bloc ton meilleur share est-il passé ?

![Démonstration de Almost](demo.gif)

## Ce qu'il affiche

- Le **nombre de bits de difficulté manquants** pour que ton meilleur share soit un bloc.
- Le même écart en clair : « a block is 1,396x harder ».
- Le share et la difficulté du réseau : « 91.0G of 127T ».
- Une jauge qui couvre les 24 derniers bits : pleine à un bloc, vide à 24 bits ou plus. Chaque bit gagné la déplace de 11°.

## Gestes et lumières

- **Tap** : bascule entre le meilleur share à vie et celui de la session.
- **Record à vie battu** : les quatre LED pulsent en orange et le titre devient « New record! » pendant une minute.

## Réglages

- Aucun.

## Données utilisées

- `best_diff_lifetime`, `best_diff_session`, `network_difficulty`, `blocks_found`. Aucune source web.

## La démonstration

Une session simulée de dix minutes, en vue session : le meilleur share grimpe toutes les 40 secondes, la jauge avance, puis la session dépasse le record à vie. **Les valeurs de share sont fictives** : le simulateur garde les valeurs du mineur fixes, donc `tools/demos.py` remplace les deux lectures du meilleur share par une session simulée. Le reste du script est celui du widget.

Pour la refaire : `uv run --with pillow python tools/demos.py almost`.

## Limites connues

- La jauge ne mesure pas une progression : le minage n'a pas de mémoire, avoir frôlé un bloc ne rapproche pas du suivant.
- Elle recule quand la difficulté du réseau monte.
- La détection de record n'a tourné que sur des valeurs simulées. Elle exige que le record à vie égale le meilleur de la session, pour ne pas clignoter quand la valeur enregistrée se charge au démarrage.
- Aucun essai sur un vrai Bitcube : tout a été vérifié dans le simulateur de Widget Studio.

## Fichiers

| Fichier | Rôle |
|---|---|
| `almost.bcs` | le script, en Bitcube Script |
| `design.json` | le reste du design : réglages, sources, lumières |
| `almost.widget.json` | le design assemblé, à ouvrir dans [Widget Studio](https://studio.powermining.io) |
| `almost.bcw` | le paquet à téléverser sur le Bitcube (Settings, Widgets) |
| `preview.png` | la page telle que le Bitcube la dessine |
| `demo.gif` | la démonstration ci-dessus |
