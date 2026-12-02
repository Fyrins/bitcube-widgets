# Luck

Ta session a-t-elle plus de chance que la moyenne ?

![Démonstration de Luck](demo.gif)

## Ce qu'il affiche

- La **part des sessions de même durée qui font moins bien** que la tienne, de 0 à 99 %.
- Une barre avec la médiane marquée au milieu : verte au-dessus, rouge en dessous.
- Ton meilleur share de la session, et le meilleur share typique à ce stade pour ton hashrate.

## Gestes et lumières

- Aucun geste. La page se met à jour toutes les 30 secondes.

## Réglages

- Aucun.

## Données utilisées

- `hashrate_hs`, `uptime_s`, `best_diff_session`. Aucune source web.

## Le calcul

Après `n` hashs, la probabilité que le meilleur share reste sous une difficulté `d` vaut `exp(-n / (d × 2^32))`. Le meilleur share médian est donc `n / (2^32 × ln 2)`, et une session `k` fois meilleure que la médiane fait mieux que `2^(-1/k)` des sessions.

Exemple : 612 GH/s pendant 24 heures donnent un meilleur share typique de 17,8 M. Avec 420 M, la session fait mieux que 97 % des sessions.
## La démonstration

Une journée de minage en six étapes : la chance retombe quand le temps passe sans meilleur share, puis remonte d'un coup avec un gros share. Chaque image est le vrai widget, rendu avec la durée et le share indiqués.

Pour la refaire : `uv run --with pillow python tools/demos.py luck`.

## Limites connues

- Le calcul prend le hashrate du moment pour toute la session. Après un changement de mode de minage, le résultat est faussé jusqu'au prochain redémarrage.
- Il suppose que « session » veut dire « depuis le démarrage », ce que la documentation ne précise pas.
- La chance passée ne dit rien de la suite.
- Aucun essai sur un vrai Bitcube : tout a été vérifié dans le simulateur de Widget Studio.

## Fichiers

| Fichier | Rôle |
|---|---|
| `luck.bcs` | le script, en Bitcube Script |
| `design.json` | le reste du design : réglages, sources, lumières |
| `luck.widget.json` | le design assemblé, à ouvrir dans [Widget Studio](https://studio.powermining.io) |
| `luck.bcw` | le paquet à téléverser sur le Bitcube (Settings, Widgets) |
| `preview.png` | la page telle que le Bitcube la dessine |
| `demo.gif` | la démonstration ci-dessus |
