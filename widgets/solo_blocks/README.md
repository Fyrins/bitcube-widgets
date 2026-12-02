# Last solo block

Le dernier bloc Bitcoin trouvé par un mineur solo.

![Démonstration de Last solo block](demo.gif)

## Ce qu'il affiche

- La **hauteur du dernier bloc** trouvé sur un pool solo, et depuis combien de temps.
- Le pool : Solo CK, Public Pool ou Braiins Solo.
- La récompense du bloc, et le nombre de blocs minés depuis.

## Gestes et lumières

- Aucun geste.
- **Nouveau bloc solo** : les LED font un tour en doré.

## Réglages

- Aucun.

## Données utilisées

- Trois sources `https://mempool.space/api/v1/mining/pool/<pool>/blocks`, rafraîchies toutes les 15 minutes.
- `block_height` pour compter les blocs depuis.

## La démonstration

L'attente de la première réponse, le dernier bloc connu, la page 50 blocs plus tard, puis un nouveau bloc trouvé par Solo CK. Les trois premières images utilisent des réponses réelles de mempool.space du 2 décembre 2026, réduites aux champs lus. **Le nouveau bloc de la dernière image est inventé.**

Pour la refaire : `uv run --with pillow python tools/demos.py solo_blocks`.

## Limites connues

- La réponse de Solo CK pèse environ 190 Ko (100 blocs) pour trois valeurs lues. Elle tient sous la limite de 256 Ko du Bitcube, mais c'est lourd : un petit point d'accès dédié serait préférable.
- Seuls trois pools sont suivis. Un bloc solo trouvé ailleurs n'apparaît pas.
- Le rendu a été vérifié avec des échantillons, jamais avec un vrai téléchargement depuis un Bitcube.
- Les LED n'attendent un nouveau bloc qu'une fois les trois pools interrogés ; si l'un ne répond jamais, elles ne se déclenchent pas.
- Aucun essai sur un vrai Bitcube : tout a été vérifié dans le simulateur de Widget Studio.

## Fichiers

| Fichier | Rôle |
|---|---|
| `solo_blocks.bcs` | le script, en Bitcube Script |
| `design.json` | le reste du design : réglages, sources, lumières |
| `solo_blocks.widget.json` | le design assemblé, à ouvrir dans [Widget Studio](https://studio.powermining.io) |
| `solo_blocks.bcw` | le paquet à téléverser sur le Bitcube (Settings, Widgets) |
| `preview.png` | la page telle que le Bitcube la dessine |
| `demo.gif` | la démonstration ci-dessus |
