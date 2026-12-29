class AFD:
    def __init__(self, etats, alphabet, initiale, finaux, transitions):
        self.etats = set(etats)
        self.alphabet = set(alphabet)
        self.initiale = initiale
        self.finaux = set(finaux)
        self.transitions = dict(transitions)
        
        if self.initiale not in self.etats:
            raise ValueError("état initial inconnu")
        if not self.finaux <= self.etats:
            raise ValueError("états finaux inconnus")
        for (depart, lettre), arrivee in self.transitions.items():
            if depart not in self.etats or arrivee not in self.etats:
                raise ValueError("flèche avec un état inconnu")
            if lettre not in self.alphabet:
                raise ValueError(f"lettre interdite: {lettre}")
        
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
    
def depuis_json(d, alphabet):
    transitions= {}
    for depart, lettre, arrivee in d["transitions"]:
        if (depart, lettre) in transitions:
            raise ValueError(f"deux flèches {lettre} depuis {depart}")
        transitions[(depart, lettre)] = arrivee
    return AFD(d["etats"], alphabet, d["initial"], d["finaux"], transitions)