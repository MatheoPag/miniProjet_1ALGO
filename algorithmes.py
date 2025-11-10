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
                temp_ligne = []
                for case in ligne :
                    temp_ligne.append(int(case))
                plateau.append(temp_ligne)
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

    def getCasesPossibles(self, coordonnees):
        x0, y0 = coordonnees

        directions = [(-1,-1), (-1,0), (-1,1),
                      (0,-1),          (0,1),
                      (1,-1), (1,0), (1,1)]
        
        cases_possibles = []

        for dx, dy in directions:
            x, y = x0 + dx, y0 + dy
            while 0 <= x < self._taille_plateau and 0 <= y < self._taille_plateau:
                if self._plateau[y][x] != 0:
                    break
                cases_possibles.append((x, y))
                x += dx
                y += dy

        return cases_possibles
    
    # sert pour le mouvement d'un pion et d'une fleche
    def possibleCase(self, curent, futur):
        return futur in self.getCasesPossibles(curent)

    def deplacerPion(self, curent, futur):
        x0, y0 = curent
        x1, y1 = futur
        self._plateau[y0][x0] = 0
        self._plateau[y1][x1] = self._player

    def placerFleche(self, case):
        x_fleche, y_fleche = case
        self._plateau[y_fleche][x_fleche] = 3
    
    def rejouer(self):
        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] in [1, 2]:
                    if self.pionPeutBouger((x, y)):
                       return True 
        return False
    def changePlayer(self):
        if self._player == 1:
            self._player = 2
        elif self._player == 2:
            self._player = 1


if __name__ == "__main__":
    # jeu = Algorithmes(None, "./test_import.txt")    # import de fichier
    jeu = Algorithmes(6)                           # utiliser une config deja existante 
    