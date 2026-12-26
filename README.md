# Lab 3 — Opérations et logique de base

## Objectif
Pratiquer les opérations arithmétiques, les comparaisons, la logique booléenne
et appliquer ces notions dans un mini-projet de calcul de réduction.

## Fichiers
- `lab3_operations.py` : opérations arithmétiques (+, -, *, /, //, %, **).
- `lab3_comparaisons.py` : opérateurs ==, !=, <, >, <= et >=.
- `lab3_logique.py` : opérateurs booléens and, or et not.
- `mini_reduction.py` : calcul interactif d'une réduction.

## Règles du mini-projet
- 10 % de réduction pour les étudiants.
- 15 % pour les clients ayant au moins 5 ans de fidélité.
- 5 € supplémentaires si le prix initial dépasse 100 €.
- Le prix final ne peut pas être inférieur à 0 €.

Les réductions sont cumulées si plusieurs conditions sont remplies.

## Exécution
Dans un terminal ouvert dans ce dossier, exécuter :

```bash
python lab3_operations.py
python lab3_comparaisons.py
python lab3_logique.py
python mini_reduction.py
```

Si nécessaire, remplacer `python` par `python3`.

## Tests conseillés
Tester le mini-projet avec plusieurs prix (80 €, 150 €), étudiant ou non,
et une fidélité de 0 ou 5 ans.
