from app.automate import AFD


def minimiser(afd):
    "algorithme de moore"    
    afd= afd.completer()
    lettres= sorted(afd.alphabet)
    
    #1- Ne garder que les états qu'on peut atteundre
    etats= [afd.initiale]
    for e in etats:
        for a in lettres:
            suivant= afd.transitions[(e, a)]
            if suivant not in etats:
                etats.append(suivant)
                
    #2- separer finaux et non finaux, puis recouper les groupes
    groupe= {e: e in afd.finaux for e in etats}
    while True:
        numeros={}
        nouveau= {}
        for e in etats:
            arrivees= tuple(groupe[afd.transitions[(e, a)]] for a in lettres)
            signature= (groupe[e], arrivees)
            nouveau[e]= numeros.setdefault(signature, len(numeros))
        stable= len(numeros)== len(set(groupe.values()))
        groupe= nouveau 
        if stable:
            break
        
     #3- un groupe devient un etat
    nom={e: f"q{groupe[e]}" for e in etats}
    transitions= {(nom[e], a): nom[afd.transitions[(e, a)]] for e in etats for a in lettres}
    finaux= {nom[e] for e in etats if e in afd.finaux}
    return AFD(set(nom.values()), lettres, nom[afd.initiale], finaux, transitions)