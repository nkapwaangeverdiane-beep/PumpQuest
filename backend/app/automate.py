class AFD:
    def __init__(self, etats, alphabet, initiale, finaux, transitions):
        self.etats = set(etats)
        self.alphabet = set(alphabet)
        self.initiale = initiale
        self.finaux = set(finaux)
        self.transitions = dict(transitions)
        
    def accepte(self, mot):
        etat= self.initiale
        for lettre in mot:
            if (etat, lettre) not in self.transitions:
                return False
            etat = self.transitions[(etat, lettre)]
        return etat in self.finaux
    
    def est_complet(self):
        return all((e, a) in self.transitions for e in self.etats for a in self.alphabet)
    
    def completer(self):
        """donne un AFD complet avec peut être un état puits s'il le faut"""
        if self.est_complet():
            return self
        puits= "puits"
        while puits in self.etats:
            puits += "_"
        etats= self.etats | {puits}
        trans= dict(self.transitions)
        for e in etats: 
            for a in self.alphabet:
                trans.setdefault((e, a), puits)
        return AFD(etats, self.alphabet, self.initiale, self.finaux, trans)