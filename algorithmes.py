from copy import deepcopy

class Algorithmes:
    def __init__(self, taille_plateau, custom=None):
        self._taille_plateau = taille_plateau
        self.__custom = custom
        self._player = 1
        self._plateau = self.initPlateau()
        self.__gagnant = 0
    
    def afficher_CLI(self):
        for ligne in self._plateau:
            print(ligne)
    
    def getTaillePlateau(self):
        return self._taille_plateau

    def getPlayer(self):
        return self._player

    def getOtherPlayer(self):
        if self._player == 1:
            return 2
        elif self._player == 2:
            return 1
        
    def setPlayer(self, value=None):
        if value:
            self._player = value
        else :
            newPlayer = self.getOtherPlayer()
            self._player = newPlayer

    def initPlateau(self):
        tailles_autorisees = [6, 8, 10, 12, 14]
        plateau = []

        if self.__custom :
            nom_fichier = self.__custom
        else :
            if self._taille_plateau not in tailles_autorisees:
                raise ValueError(f"Taille de plateau invalide : {self._taille_plateau}. Choisir parmi {tailles_autorisees}.")
            dico = {
                6: "six",
                8: "huit",
                10: "dix",
                12: "douze",
                14: "quatorze"
            }
            nom_fichier = f"./config/{dico[self._taille_plateau]}.txt"
        
        with open(nom_fichier, "r") as fichier:
            lignes = [ligne.strip() for ligne in fichier]
            if self.__custom:
                self._taille_plateau = len(lignes[0])
            for ligne in lignes:
                temp_ligne = []
                for case in ligne :
                    temp_ligne.append(int(case))
                plateau.append(temp_ligne)
        
        compteur_fleche = 0
        for ligne in plateau:
            for case in ligne:
                if case == 3:
                    compteur_fleche += 1

        if compteur_fleche % 2 == 0:
            self._player = 1
        else : 
            self._player = 2

        return plateau

    def setPlateau(self, plateau):
        self._plateau = plateau

    def getPlateau(self, coordonnees=None):
        if coordonnees :
            x, y = coordonnees
            return self._plateau[y][x]
        else : 
            return deepcopy(self._plateau)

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
    
    def getPionJoueur(self, joueur):
        liste_pion = []
        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] == joueur:
                    liste_pion.append((x, y))
        return liste_pion
    
    # sert pour le mouvement d'un pion et d'une fleche
    def possibleCase(self, current, futur):
        return futur in self.getCasesPossibles(current)

    def deplacerPion(self, current, futur):
        x0, y0 = current
        x1, y1 = futur
        self._plateau[y0][x0] = 0
        self._plateau[y1][x1] = self._player

    def placerFleche(self, case):
        x_fleche, y_fleche = case
        self._plateau[y_fleche][x_fleche] = 3
    
    def rejouer(self):
        otherPlayer = self.getOtherPlayer()
        nb_mouv_p1 = 0
        nb_mouv_p2 = 0

        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] == self._player:
                    nb_mouv_p1 += len(self.getCasesPossibles((x, y)))
                elif self._plateau[y][x] == otherPlayer:
                    nb_mouv_p2 += len(self.getCasesPossibles((x, y)))

        if nb_mouv_p1 == 0 or nb_mouv_p2 == 0:
            if nb_mouv_p1 > 0:
                self.__gagnant = self._player
            elif nb_mouv_p2 > 0:
                self.__gagnant = otherPlayer
            return False
        
        return True

    def getGagnant(self):
        return self.__gagnant

if __name__ == "__main__":
    # jeu = Algorithmes(None, "./test_import.txt")    # import de fichier
    jeu = Algorithmes(6)                           # utiliser une config deja existante 
    