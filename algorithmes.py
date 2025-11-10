class Algorithmes:
    def __init__(self, largeur_plateau, custom=None):
        self._largeur_plateau = largeur_plateau
        self._plateau = self.getPlateau(largeur_plateau, custom)
        self.afficher_CLI()
    
    def afficher_CLI(self):
        for ligne in self._plateau:
            print(ligne)
    
    def getPlateau(self, largeur_plateau, custom):
        tailles_autorisees = [6, 8, 10, 12, 14]
        plateau = []

        if custom :
            nom_fichier = custom
        else :
            if largeur_plateau not in tailles_autorisees:
                raise ValueError(f"Taille de plateau invalide : {largeur_plateau}. Choisir parmi {tailles_autorisees}.")
            dico = {
                6: "six",
                8: "huit",
                10: "dix",
                12: "douze",
                14: "quatorze"
            }
            nom_fichier = f"./config/{dico[largeur_plateau]}.txt"
        
        with open(nom_fichier, "r") as fichier:
            lignes = [ligne.strip() for ligne in fichier]
            if custom:
                self._largeur_plateau = len(lignes[0])
            for ligne in lignes:
                plateau.append(list(ligne))

        return plateau

if __name__ == "__main__":
    # jeu = Algorithmes(None, "./test_import.txt")   # import de fichier
    jeu = Algorithmes(14)                       # utiliser une config deja existante 