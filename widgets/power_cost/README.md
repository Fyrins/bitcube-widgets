# Power cost

Ce que coûte l'électricité du Bitcube, et ce qu'elle achète.

![Démonstration de Power cost](demo.gif)

## Ce qu'il affiche

- Le **coût par jour** au prix du kWh que tu as réglé.
- La puissance mesurée et la consommation par jour.
- Le coût par mois (30,44 jours) et par an (365,25 jours).
- La chance de trouver un bloc aujourd'hui, pour mettre le coût en regard.

## Gestes et lumières

- Aucun geste. La page suit la puissance du mineur toutes les 30 secondes.

## Réglages

- **Price per kWh** : ton prix du kWh, taxes comprises (0,25 par défaut).
- **Currency** : le texte affiché après les montants (`EUR` par défaut). Le signe € n'existe pas dans les polices du Bitcube.

## Données utilisées

- `power_w`, `hashrate_hs`, `network_difficulty`. Aucune source web.

## La démonstration

Trois niveaux de puissance, puis deux réglages de prix différents, puis le mineur à l'arrêt. Chaque image est le vrai widget, rendu avec les valeurs indiquées en légende.

Pour la refaire : `uv run --with pillow python tools/demos.py power_cost`.

## Limites connues

- Le coût est une projection de la puissance du moment, pas une consommation mesurée dans le temps.
- La saisie d'un prix décimal dans le formulaire de réglages du Bitcube n'a pas été essayée.
- Aucun essai sur un vrai Bitcube : tout a été vérifié dans le simulateur de Widget Studio.

## Fichiers

| Fichier | Rôle |
|---|---|
| `power_cost.bcs` | le script, en Bitcube Script |
| `design.json` | le reste du design : réglages, sources, lumières |
| `power_cost.widget.json` | le design assemblé, à ouvrir dans [Widget Studio](https://studio.powermining.io) |
| `power_cost.bcw` | le paquet à téléverser sur le Bitcube (Settings, Widgets) |
| `preview.png` | la page telle que le Bitcube la dessine |
| `demo.gif` | la démonstration ci-dessus |
