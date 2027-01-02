# PumpQuest, backend (groupe 10)

PumpQuest est un jeu pour s'entraîner aux automates finis déterministes (AFD) et au lemme de l'étoile. Ce dossier contient la partie serveur, écrite en Python avec Flask.

## Installation (Windows)

Depuis le dossier `backend` :

    py -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

## Lancer le serveur

    py -m flask --app app.api run

Le serveur répond sur `http://127.0.0.1:5000`. Pour le joindre depuis un téléphone sur le même Wi-Fi, ajouter `--host=0.0.0.0` et utiliser l'adresse IP du PC.

## Tests

    py -m pytest

## Organisation du code

| Fichier | Rôle |
| --- | --- |
| `app/automate.py` | classe AFD : validation, lecture d'un mot, état puits |
| `app/equivalence.py` | automate produit et parcours en largeur |
| `app/minimisation.py` | algorithme de Moore |
| `app/langages.py` | test d'appartenance pour chaque langage du module 2 |
| `app/lemme.py` | étapes et règles d'une partie |
| `app/score.py` | points et étoiles |
| `app/base.py` | sauvegarde de la progression |
| `app/exercices.json` | les 15 exercices et leurs AFD de référence |
| `app/api.py` | routes appelées par l'interface |

## Module 1 : correction d'un AFD

L'AFD de l'élève et l'AFD de référence sont complétés avec un état puits, puis parcourus ensemble en largeur. Le premier couple d'états où l'un accepte et l'autre refuse donne le plus court contre-exemple. Si aucun couple de ce type n'existe, les deux automates reconnaissent le même langage.

Les exercices se débloquent dans l'ordre. Une réussite vaut 100 points, moins 15 par erreur différente commise auparavant, avec un minimum de 20. Trois étoiles à partir de 80 points, deux à partir de 50.

## Module 2 : lemme de l'étoile

Le joueur 1 (défenseur) soutient que le langage est régulier, le joueur 2 (adversaire) le contraire.

1. Le défenseur choisit p (de 1 à 30).
2. L'adversaire propose un mot w du langage, avec |w| ≥ p.
3. Le défenseur découpe w = xyz, avec |y| > 0 et |xy| ≤ p.
4. L'adversaire choisit i (de 0 à 20). Si xyⁱz sort du langage, il gagne.

Chaque étape réussie vaut 10 points, la victoire 30. Un mot ou un découpage refusé coûte 5 points, une seule fois par type d'erreur.

Langages : `anbn`, `palindromes`, `ww` (non réguliers), `a*b*`, `pair_de_a` (réguliers).

## Routes

| Méthode et adresse | Corps JSON envoyé |
| --- | --- |
| GET `/api/exercices` | |
| GET `/api/exercices/{id}` | |
| POST `/api/exercices/{id}/soumettre` | `{"pseudo": "...", "automate": {...}}` |
| GET `/api/joueurs/{pseudo}/progression` | |
| GET `/api/langages` | |
| POST `/api/parties` | `{"langage": "anbn"}` |
| GET `/api/parties/{id}` | |
| POST `/api/parties/{id}/p` | `{"p": 3}` |
| POST `/api/parties/{id}/mot` | `{"mot": "aaabbb"}` |
| POST `/api/parties/{id}/decoupage` | `{"x": "a", "y": "a", "z": "abbb"}` |
| POST `/api/parties/{id}/i` | `{"i": 2}` |

Format d'un automate :

    {
      "etats": ["q0", "q1"],
      "initial": "q0",
      "finaux": ["q0"],
      "transitions": [["q0", "a", "q1"], ["q1", "a", "q0"],
                      ["q0", "b", "q0"], ["q1", "b", "q1"]]
    }

## Limites

- Les parties du module 2 sont gardées en mémoire : elles disparaissent au redémarrage du serveur.
- La progression est enregistrée dans un fichier JSON, sans mot de passe. Un pseudo suffit à la retrouver.
- Le serveur de développement de Flask convient à la démonstration, pas à une mise en ligne.
- La victoire d'une manche ne prouve pas qu'un langage est régulier. La réponse enregistrée (`langage_regulier`) est affichée en fin de partie.
