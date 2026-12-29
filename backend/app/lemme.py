from app.langages import LANGAGES, appartient


class ErreurJeu(Exception):
    pass
class Partie:
    def __init__(self, langage):
        if langage not in LANGAGES:
            raise ErreurJeu("langage inconnu")
        self.langage = langage
        self.etape = "p"
        self.gagnant = None

    def verifier_etape(self, etape):
        if self.etape != etape:
            raise ErreurJeu(f"étape attendue : {self.etape}")

    def choisir_p(self, p):
        self.verifier_etape("p")
        if not 1 <= p <= 30:
            raise ErreurJeu("p doit être entre 1 et 30")
        self.p = p
        self.etape = "mot"

    def proposer_mot(self, w):
        self.verifier_etape("mot")
        if len(w) < self.p:
            raise ErreurJeu("mot trop court")
        if not appartient(self.langage, w):
            raise ErreurJeu("mot hors du langage")
        self.w = w
        self.etape = "decoupage"

    def decouper(self, x, y, z):
        self.verifier_etape("decoupage")
        if x + y + z != self.w:
            raise ErreurJeu("xyz ne redonne pas w")
        if y == "":
            raise ErreurJeu("y est vide")
        if len(x + y) > self.p:
            raise ErreurJeu("xy dépasse p")
        self.x, self.y, self.z = x, y, z
        self.etape = "i"

    def choisir_i(self, i):
        self.verifier_etape("i")
        if not 0 <= i <= 20:
            raise ErreurJeu("i doit être entre 0 et 20")
        mot = self.x + self.y * i + self.z
        if appartient(self.langage, mot):
            self.gagnant = "defenseur"
        else:
            self.gagnant = "adversaire"
        self.etape = "fini"
        return mot