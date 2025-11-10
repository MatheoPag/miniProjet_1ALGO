class Algorithmes:
    def __init__(self, taille_plateau, custom=None):
        self._taille_plateau = taille_plateau
        self._plateau = self.getPlateau(taille_plateau, custom)
        self._player = 1
        self.afficher_CLI()
    
    def afficher_CLI(self):
        for ligne in self._plateau:
            print(ligne)
    
    def getPlateau(self, taille_plateau, custom):
        tailles_autorisees = [6, 8, 10, 12, 14]
        plateau = []

        if custom :
            nom_fichier = custom
        else :
            if taille_plateau not in tailles_autorisees:
                raise ValueError(f"Taille de plateau invalide : {taille_plateau}. Choisir parmi {tailles_autorisees}.")
            dico = {
                6: "six",
                8: "huit",
                10: "dix",
                12: "douze",
                14: "quatorze"
            }
            nom_fichier = f"./config/{dico[taille_plateau]}.txt"
        
        with open(nom_fichier, "r") as fichier:
            lignes = [ligne.strip() for ligne in fichier]
            if custom:
                self._taille_plateau = len(lignes[0])
            for ligne in lignes:
                plateau.append(list(ligne))

        return plateau

    def pionPeutBouger(self, coordonnees):
        x0, y0 = coordonnees
        liste_cases_voisin = [(-1,-1), (-1, 0), (-1, 1),
                              (0, -1),          (0, 1),
                              (1, -1), (1, 0), (1, 1)]
        
        for x1, y1 in liste_cases_voisin:
            x2, y2 = x0 + x1, y0 + y1
            if 0 <= x2 < self._taille_plateau and 0 <= y2 < self._taille_plateau :
                if self._plateau[y2][x2] == 0:
                    return True
        return False
                
    def possiblePion(self, coordonnees):
        x, y = coordonnees
        return self._plateau[y][x] == self._player and self.pionPeutBouger(coordonnees)

    # sert pour le mouvement d'un pion et d'une fleche
    def possibleCase(self, curent, futur):
        x0, y0 = curent
        x1, y1 = futur
        nb_pas_x = x1 - x0
        nb_pas_y = y1 - y0

        # si on ne bouge pas
        if nb_pas_x == 0 and nb_pas_y == 0:
            return False  
        
        # si on bouge dans une direction interdite 
        # nb_pas_x == 0                     -> mouvement vertical
        # nb_pas_y == 0                     -> mouvement horizontal 
        # abs(nb_pas_x) == abs(nb_pas_y)    -> mouvement diagonale 
        if not (nb_pas_x == 0 or nb_pas_y == 0 or abs(nb_pas_x) == abs(nb_pas_y)):
            return False
        
        # determiner le pas unitaire pour chaque axe 
        pas_uni_x = 0 if nb_pas_x == 0 else nb_pas_x // abs(nb_pas_x)
        pas_uni_y = 0 if nb_pas_y == 0 else nb_pas_y // abs(nb_pas_y)
        
        # verifier si la case d'arrive est vide
        if self._plateau[y1][x1] != 0:
            return False
        
        # tester si chaque case sur le chemin est vide
        x, y = x0 + pas_uni_x, y0 + pas_uni_y # on pass la case de depart
        while (x, y) != (x1, y1):
            if self._plateau[y][x] != 0:
                return False
            x += pas_uni_x
            y += pas_uni_y

        return True

    def deplacerPion(self, curent, futur):
        x0, y0 = curent
        x1, y1 = futur
        self._taille_plateau[y0][x0] = 0
        self._taille_plateau[y1][x1] = self._player

    def placerFleche(self, case):
        x_fleche, y_fleche = case
        self._taille_plateau[y_fleche][x_fleche] = 3
    
    def rejouer(self):
        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] in [1, 2]:
                    if self.pionPeutBouger((x, y)):
                       return True 
        return False


if __name__ == "__main__":
    # jeu = Algorithmes(None, "./test_import.txt")    # import de fichier
    jeu = Algorithmes(14)                           # utiliser une config deja existante 