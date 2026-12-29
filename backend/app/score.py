def etoiles(points):
    if points >= 80:
        return 3
    if points >= 50:
        return 2
    if points > 0:
        return 1
    return 0


class ScoreExercice:
    """Module 1 : un joueur sur un exercice."""

    def __init__(self):
        self.tentatives = 0
        self.erreurs = set()
        self.points = 0

    def soumettre(self, contre_exemple):
        self.tentatives += 1
        if contre_exemple is None:
            gagnes = max(20, 100 - 15 * len(self.erreurs))
            self.points = max(self.points, gagnes)
        else:
            self.erreurs.add(contre_exemple)


class ScorePartie:
    """Module 2 : les deux joueurs d'une partie."""

    def __init__(self):
        self.points = {"defenseur": 0, "adversaire": 0}
        self.erreurs = set()

    def reussite(self, role):
        self.points[role] += 10

    def erreur(self, role, code):
        if (role, code) not in self.erreurs:
            self.erreurs.add((role, code))
            self.points[role] -= 5

    def victoire(self, role):
        self.points[role] += 30