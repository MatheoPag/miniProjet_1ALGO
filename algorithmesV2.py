from copy import deepcopy
from random import choice


##############################################################################
############################### VERSION 2.0  #################################
##############################################################################

class AlgorithmesV2:
    def __init__(self, taille_plateau, fichier_personnalise=None):
        self._taille_plateau = taille_plateau
        self.__fichier_personnalise = fichier_personnalise
        self._joueur = 1
        self._plateau = self.initPlateau()
        self.__gagnant = 0


    def initPlateau(self):
        tailles_autorisees = [6, 8, 10, 12, 14]
        plateau = []

        if self.__fichier_personnalise :
            nom_fichier = self.__fichier_personnalise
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
            if self.__fichier_personnalise:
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
            self._joueur = 1
        else : 
            self._joueur = 2

        return plateau
    

    def setPlateau(self, plateau):
        self._plateau = plateau


    def getPlateau(self, coordonnees=None):
        if coordonnees :
            x, y = coordonnees
            return self._plateau[y][x]
        else : 
            return deepcopy(self._plateau)


    def getTaillePlateau(self):
        return self._taille_plateau


    def setJoueur(self, valeur=None):
        if valeur:
            self._joueur = valeur
        else :
            nouveauJoueur = self.getAutreJoueur()
            self._joueur = nouveauJoueur


    def getJoueur(self):
        return self._joueur

    
    def getAutreJoueur(self):
        if self._joueur == 1:
            return 2
        elif self._joueur == 2:
            return 1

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


    def pionJouable(self, coordonnees):
        x, y = coordonnees
        if not (0 <= x < self._taille_plateau and 0 <= y < self._taille_plateau):
            return False 
        return self._plateau[y][x] == self._joueur and self.pionPeutBouger(coordonnees)


    def getCasesPossibles(self, coordonnees):
        x0, y0 = coordonnees

        directions = [(-1,-1), (-1,0), (-1,1),
                    (0,-1),          (0,1),
                    (1,-1), (1,0), (1,1)]
        
        cases_possibles = []

        for dx, dy in directions:
            x, y = x0 + dx, y0 + dy
            while 0 <= x < self._taille_plateau and 0 <= y < self._taille_plateau:
                if self._plateau[y][x] == 3 - self._joueur or self._plateau[y][x] == self._joueur:
                    cases_possibles.append((x, y))
                    break
                elif self._plateau[y][x] == 3:
                    break
                cases_possibles.append((x, y))
                x += dx
                y += dy

        return cases_possibles
    
    def getTirsPossibles(self, coordonnees):
        x0, y0 = coordonnees

        directions = [(-1,-1), (-1,0), (-1,1),
                    (0,-1),          (0,1),
                    (1,-1), (1,0), (1,1)]
        
        tirs_possibles = []

        for dx, dy in directions:
            x, y = x0 + dx, y0 + dy
            while 0 <= x < self._taille_plateau and 0 <= y < self._taille_plateau:
                if self._plateau[y][x] !=0:
                    break
                tirs_possibles.append((x, y))
                x += dx
                y += dy

        return tirs_possibles


    def getPionsJoueur(self, joueur):
        liste_pion = []
        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] == joueur:
                    liste_pion.append((x, y))
        return liste_pion


    def casePossible(self, actuel, futur):
        return futur in self.getCasesPossibles(actuel)
    
    def tirPossible(self, actuel, futur):
        return futur in self.getTirsPossibles(actuel)


    def deplacerPion(self, actuel, futur):
        x0, y0 = actuel
        x1, y1 = futur
        self._plateau[y0][x0] = 0
        self._plateau[y1][x1] = self._joueur


    def placerFleche(self, case):
        x_fleche, y_fleche = case
        self._plateau[y_fleche][x_fleche] = 3


    def rejouer(self):
        autreJoueur = self.getAutreJoueur()
        nb_mouv_j1 = 0
        nb_mouv_j2 = 0
        pion_present = 0

        # Check si mouvement possible
        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] == self._joueur:
                    nb_mouv_j1 += len(self.getCasesPossibles((x, y)))
                elif self._plateau[y][x] == autreJoueur:
                    nb_mouv_j2 += len(self.getCasesPossibles((x, y)))

        # Check si pion encore présent
        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] == autreJoueur:
                    pion_present += 1
        print(pion_present)

        if nb_mouv_j1 == 0 or nb_mouv_j2 == 0:
            if nb_mouv_j1 > 0:
                self.__gagnant = self._joueur
            elif nb_mouv_j2 > 0:
                self.__gagnant = autreJoueur
            return False
        elif pion_present == 0:
            self.__gagnant = self._joueur
            return False

        return True


    def getPionBot(self, i_bot=2):
        liste_pion_jouable = [coordonnees for coordonnees in self.getPionsJoueur(i_bot) if self.pionPeutBouger(coordonnees)]
        if len(liste_pion_jouable) > 0:
            return choice(liste_pion_jouable)


    def getPlacementBot(self, actuel):
        return choice(self.getTirsPossibles(actuel))


    def getGagnant(self):
        return self.__gagnant


##############################################################################
############################### VERSION 1.0  #################################
##############################################################################

class Algorithmes:
    def __init__(self, taille_plateau, fichier_personnalise=None):
        self._taille_plateau = taille_plateau
        self.__fichier_personnalise = fichier_personnalise
        self._joueur = 1
        self._plateau = self.initPlateau()
        self.__gagnant = 0


    def initPlateau(self):
        tailles_autorisees = [6, 8, 10, 12, 14]
        plateau = []

        if self.__fichier_personnalise :
            nom_fichier = self.__fichier_personnalise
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
            if self.__fichier_personnalise:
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
            self._joueur = 1
        else : 
            self._joueur = 2

        return plateau
    

    def setPlateau(self, plateau):
        self._plateau = plateau


    def getPlateau(self, coordonnees=None):
        if coordonnees :
            x, y = coordonnees
            return self._plateau[y][x]
        else : 
            return deepcopy(self._plateau)


    def getTaillePlateau(self):
        return self._taille_plateau


    def setJoueur(self, valeur=None):
        if valeur:
            self._joueur = valeur
        else :
            nouveauJoueur = self.getAutreJoueur()
            self._joueur = nouveauJoueur


    def getJoueur(self):
        return self._joueur

    
    def getAutreJoueur(self):
        if self._joueur == 1:
            return 2
        elif self._joueur == 2:
            return 1
        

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


    def pionJouable(self, coordonnees):
        x, y = coordonnees
        if not (0 <= x < self._taille_plateau and 0 <= y < self._taille_plateau):
            return False 
        return self._plateau[y][x] == self._joueur and self.pionPeutBouger(coordonnees)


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


    def getTirsPossibles(self, coordonnees):
        x0, y0 = coordonnees

        directions = [(-1,-1), (-1,0), (-1,1),
                    (0,-1),          (0,1),
                    (1,-1), (1,0), (1,1)]
        
        tirs_possibles = []

        for dx, dy in directions:
            x, y = x0 + dx, y0 + dy
            while 0 <= x < self._taille_plateau and 0 <= y < self._taille_plateau:
                if self._plateau[y][x] !=0:
                    break
                tirs_possibles.append((x, y))
                x += dx
                y += dy

        return tirs_possibles
    

    def getPionsJoueur(self, joueur):
        liste_pion = []
        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] == joueur:
                    liste_pion.append((x, y))
        return liste_pion


    def casePossible(self, actuel, futur):
        return futur in self.getCasesPossibles(actuel)

    def tirPossible(self, actuel, futur):
        return futur in self.getTirsPossibles(actuel)

    def deplacerPion(self, actuel, futur):
        x0, y0 = actuel
        x1, y1 = futur
        self._plateau[y0][x0] = 0
        self._plateau[y1][x1] = self._joueur


    def placerFleche(self, case):
        x_fleche, y_fleche = case
        self._plateau[y_fleche][x_fleche] = 3


    def rejouer(self):
        autreJoueur = self.getAutreJoueur()
        nb_mouv_j1 = 0
        nb_mouv_j2 = 0

        for y in range(self._taille_plateau):
            for x in range(self._taille_plateau):
                if self._plateau[y][x] == self._joueur:
                    nb_mouv_j1 += len(self.getCasesPossibles((x, y)))
                elif self._plateau[y][x] == autreJoueur:
                    nb_mouv_j2 += len(self.getCasesPossibles((x, y)))

        if nb_mouv_j1 == 0 or nb_mouv_j2 == 0:
            if nb_mouv_j1 > 0:
                self.__gagnant = self._joueur
            elif nb_mouv_j2 > 0:
                self.__gagnant = autreJoueur
            return False
        
        return True


    def getPionBot(self, i_bot=2):
        liste_pion_jouable = [coordonnees for coordonnees in self.getPionsJoueur(i_bot) if self.pionPeutBouger(coordonnees)]
        if len(liste_pion_jouable) > 0:
            return choice(liste_pion_jouable)


    def getPlacementBot(self, actuel):
        return choice(self.getCasesPossibles(actuel))


    def getGagnant(self):
        return self.__gagnant