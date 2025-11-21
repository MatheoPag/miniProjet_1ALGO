from algorithmesV2 import *
import tkinter as tk
import pygame
from tkinter import filedialog
from tkinter import messagebox
from random import choice
from PIL import ImageTk, Image
import os

##############################################################################
# Note : Installations requises : Olympus et RomanSD (voir dossier /fonts)  #
##############################################################################

class Jeu:
    def __init__(self):
        #palette de couleur 
        self.dico_couleur = {0 : "#000", 1 : "#FFF", 2 : "#000", 3 : "#BFBFBF"}
        self.dore = "#E3C85B"
        self.beige = "#F3E9D2"
        self.bCasse = "#F8F5E9"

        self.__root = tk.Tk()
        self.__root.title("Jeu de Walter Zamkauskas")
        # self.__root.geometry("800x600")
        self.__root.config(background=self.bCasse)
        pygame.mixer.init()

        self.__taille_case = tk.IntVar(value=75)
        self.__algorithmes = None

        self.__menu_frame = tk.Frame(self.__root)
        self.__menu_frame.config(background=self.bCasse, bd=5, highlightbackground=self.dore, highlightthickness=3)
        self.__jeu_frame = tk.Frame(self.__root)
        self.__jeu_frame.config(background=self.bCasse)
        
        self.page_menu()
        self.__root.mainloop()

    def importPolice(self, police_fichier, police_nom):
        base_path = os.path.dirname(os.path.abspath(__file__))
        font_path = os.path.join(base_path, "font", police_fichier)
        self.__root.tk.call("font", "create", police_nom, "-family", police_nom, "-size", 14, "-weight", "normal", "-file", font_path)

    def page_menu(self):
        #self.__root.config(background=self.bCasse)

        self.__titre = tk.Label(self.__menu_frame, text="Amazons Game", fg="#000", font=("Olympus", 60, "bold"), bg=self.bCasse)
        self.__titre.pack(pady=15, padx=50)

        self.__optionLabel = tk.Label(self.__menu_frame, text="Options :", fg="#000", font=("RomanSD", 15, "bold"), bg=self.bCasse)
        self.__optionLabel.pack(pady=5)

        self.__version_frame = tk.Frame(self.__menu_frame, bg=self.bCasse)
        self.__version_frame.pack()
        self.__version = tk.BooleanVar(value=True)
        self.__version_label = tk.Label(self.__version_frame, text="Manger pion ", fg="#000", font=("RomanSD"), bg=self.bCasse)
        self.__version_check = tk.Checkbutton(self.__version_frame, variable=self.__version, bg=self.bCasse, highlightthickness=0, activebackground=self.bCasse, highlightbackground=self.bCasse)
        self.__version_label.pack(side="left", pady=5)
        self.__version_check.pack(side="right", pady=5)

        self.__bot_frame = tk.Frame(self.__menu_frame, bg=self.bCasse)
        self.__bot_frame.pack()
        self.__bot = tk.BooleanVar(value=True)
        self.__bot_label = tk.Label(self.__bot_frame, text="Jouer contre l'ordinateur ? ", fg="#000", font=("RomanSD"), bg=self.bCasse)
        self.__bot_check = tk.Checkbutton(self.__bot_frame, variable=self.__bot, bg=self.bCasse, highlightthickness=0, activebackground=self.bCasse, highlightbackground=self.bCasse)
        self.__bot_label.pack(side="left")
        self.__bot_check.pack(side="right")

        self.__taille_case_frame = tk.Frame(self.__menu_frame, bg=self.bCasse)
        self.__taille_case_frame.pack()
        self.__taille_case_label = tk.Label(self.__taille_case_frame, text="Taille de case :", fg="#000", font=("RomanSD"), bg=self.bCasse)
        self.__taille_case_label.pack(side="left")
        self.__taille_case_entree = tk.Entry(self.__taille_case_frame, textvariable=self.__taille_case, fg="#000", font=("RomanSD"))
        self.__taille_case_entree.config(bg=self.beige, highlightbackground=self.bCasse, width=3)
        self.__taille_case_entree.pack(side="right", padx=15)

        self.__taille_plateau_label = tk.Label(self.__menu_frame, text="Taille du plateau :", fg="#000", font=("RomanSD", 15, "bold"), bg=self.bCasse)
        self.__taille_plateau_label.pack(pady=15)

        self.__colonnes_frame = tk.Frame(self.__menu_frame, bg=self.bCasse)
        self.__colonnes_frame.pack()#

        col_gauche = tk.Frame(self.__colonnes_frame, bg=self.bCasse)
        col_gauche.pack(side="left", padx=10)

        col_droite = tk.Frame(self.__colonnes_frame, bg=self.bCasse)
        col_droite.pack(side="left", padx=10)
        largeur_btn = 18
        couleur_btn = self.beige

        bouton6 = tk.Button(col_gauche, width=largeur_btn, text="6x6", font=("RomanSD"), command=lambda : self.lancer_jeu(6), bg=couleur_btn, activebackground=self.bCasse, highlightbackground=self.bCasse,
                            relief="flat", borderwidth=0, highlightthickness=0)
        bouton6.pack(pady=3)
        bouton8 = tk.Button(col_droite, width=largeur_btn, text="8x8", font=("RomanSD"), command=lambda : self.lancer_jeu(8), bg=couleur_btn, activebackground=self.bCasse, highlightbackground=self.bCasse)
        bouton8.pack(pady=3)
        bouton10 = tk.Button(col_gauche, width=largeur_btn, text="10x10", font=("RomanSD"), command=lambda : self.lancer_jeu(10), bg=couleur_btn, activebackground=self.bCasse, highlightbackground=self.bCasse)
        bouton10.pack(pady=3)
        bouton12 = tk.Button(col_droite, width=largeur_btn, text="12x12", font=("RomanSD"), command=lambda : self.lancer_jeu(12), bg=couleur_btn, activebackground=self.bCasse, highlightbackground=self.bCasse)
        bouton12.pack(pady=3)
        bouton14 = tk.Button(col_gauche, width=largeur_btn, text="14x14", font=("RomanSD"), command=lambda : self.lancer_jeu(14), bg=couleur_btn, activebackground=self.bCasse, highlightbackground=self.bCasse)
        bouton14.pack(pady=3)
        boutonImport = tk.Button(col_droite, width=largeur_btn, text="Importer plateau", font=("RomanSD"), command=self.importer_fichier, bg="#B8B8B8", activebackground=self.bCasse, highlightbackground=self.bCasse)
        boutonImport.pack(pady=3)

        space = tk.Frame(self.__menu_frame)
        space.pack(pady=10)

        self.__jeu_frame.pack_forget()
        self.__menu_frame.pack(padx=150, pady=75)


    def page_jeu(self):

        taille_case = self.__taille_case.get()
        self.__largeur = taille_case * self.__algorithmes.getTaillePlateau()
        self.__hauteur = taille_case * self.__algorithmes.getTaillePlateau()
        self.__rayon = taille_case * 0.75
        self.__canvas = tk.Canvas(self.__jeu_frame)
        self.__canvas.config(width = self.__largeur, height = self.__hauteur, highlightthickness=1, bd=0, bg=self.bCasse)
        self.__canvas.pack()
        self.__canvas.bind("<Button-1>", self.gererClic)
        self.__selection = ()
        
        self.MAJGrille()
        self.__joueurText = tk.StringVar()
        self.__joueur_label = tk.Label(self.__jeu_frame, textvariable=self.__joueurText, fg="#000", font=("RomanSD", 18), bg=self.bCasse)
        self.MAJJoueurText()
        self.__joueur_label.pack(pady=10)
        self.__action = tk.StringVar(value="Choisir un pion")
        self.__action_label = tk.Label(self.__jeu_frame, textvariable=self.__action, fg="#000", font=("RomanSD", 18), bg=self.bCasse)
        self.__action_label.pack()
        
        boutonExport = tk.Button(self.__jeu_frame, pady=5, text="Sauvegarder", fg="#000", font=("RomanSD", 18), bg=self.bCasse, command=self.exportPartie, activebackground=self.bCasse, highlightbackground=self.bCasse)
        boutonExport.pack(pady=3)
        
        self.__root.geometry(f"{self.__largeur+60}x{self.__hauteur+180}")
        self.__menu_frame.pack_forget()
        self.__jeu_frame.pack(padx=25, pady=25)


    def importer_fichier(self):
        chemin_fichier = filedialog.askopenfilename(
            title="Importer un plateau",
            filetypes=[("Fichiers texte", "*.txt")]
        )
        if chemin_fichier:
            # self.__algorithmes = Algorithmes(None, chemin_fichier)
            if self.__version.get():
                self.__algorithmes = AlgorithmesV2(None, chemin_fichier)
            else:
                self.__algorithmes = Algorithmes(None, chemin_fichier)
            self.page_jeu()


    def lancer_jeu(self, t):
        if self.__version.get():
            self.__algorithmes = AlgorithmesV2(t)
        else:
            self.__algorithmes = Algorithmes(t)

        # self.__algorithmes = lancer_version(t)
        self.page_jeu()


    def MAJGrille(self):
        taille_case = self.__taille_case.get()
        self.images_cache = []
        for ligne in range(self.__algorithmes.getTaillePlateau()):
            for col in range(self.__algorithmes.getTaillePlateau()):
                case = self.__algorithmes.getPlateau((col, ligne))

                start_r = (col*taille_case, ligne*taille_case)
                end_r = (start_r[0]+taille_case, start_r[1]+taille_case)
                self.__canvas.create_rectangle(start_r[0]+1, start_r[1]+1, end_r[0], end_r[1], fill=self.beige, outline="#B7B7B7")
                centre_x = start_r[0] + taille_case / 2
                centre_y = start_r[1] + taille_case / 2

                if case in [1, 2]: 
                    dico_chemin = {1: "images/head-pit.png", 2:"images/head-darkpit.png"}
                    image = Image.open(dico_chemin[case]).resize((taille_case - 4, taille_case - 4)) 
                    img_tk = ImageTk.PhotoImage(image)
                    self.images_cache.append(img_tk)
                    self.__canvas.create_image(
                        centre_x, centre_y,
                        image=img_tk,
                        anchor="center"
                    )

                if case == 3:
                    image = Image.open("images/nuage.png").resize((taille_case - 4, taille_case - 4)) 
                    img_tk = ImageTk.PhotoImage(image)
                    self.images_cache.append(img_tk)
                    self.__canvas.create_image(
                        centre_x, centre_y,
                        image=img_tk,
                        anchor="center"
                    )


    def dessinerPossibles(self, coordonnees):
        self.__canvas.delete("possible")
        x, y = coordonnees
        liste = self.__algorithmes.getCasesPossibles(coordonnees)
        taille_case = self.__taille_case.get()
        marge = self.__taille_case.get()*0.6
        for case in liste:
            x = case[0] * taille_case
            y = case[1] * taille_case

            x1, y1 = x + marge, y + marge
            x2, y2 = x + taille_case - marge, y + taille_case - marge

            centre_x = x + taille_case / 2
            centre_y = y + taille_case / 2

            if self.__action.get() == "Choisir une destination":
                if self.__algorithmes._plateau[case[1]][case[0]] == 1 or self.__algorithmes._plateau[case[1]][case[0]] == 2:
                    image = Image.open("images/cible-rouge.png").resize((taille_case - 25, taille_case - 25)) 
                    img_tk = ImageTk.PhotoImage(image)
                    self.images_cache.append(img_tk)
                    self.__canvas.create_image(
                        centre_x, centre_y,
                        image=img_tk,
                        anchor="center"
                    )
                else:
                    self.__canvas.create_oval(x1, y1, x2, y2, fill="#5CC9A7", outline='', tags="possible")

    def dessinerTirsPossibles(self, coordonnees):
        self.__canvas.delete("possible")
        x, y = coordonnees
        liste = self.__algorithmes.getTirsPossibles(coordonnees)
        taille_case = self.__taille_case.get()
        marge = self.__taille_case.get()*0.6
        for case in liste:
            x = case[0] * taille_case
            y = case[1] * taille_case

            x1, y1 = x + marge, y + marge
            x2, y2 = x + taille_case - marge, y + taille_case - marge

            if self.__action.get() == "Placer un nuage":
                if self.__algorithmes._joueur == 1:
                    couleur = '#4191c3'
                elif self.__algorithmes._joueur == 2:
                    couleur = '#683f8f'
                self.__canvas.create_oval(x1, y1, x2, y2, fill=couleur, outline='', tags="possible")


    def dessinerSelection(self, coordonnees):
        x, y = coordonnees
        taille_case = self.__taille_case.get()
        rayon_selection = taille_case * 0.9
        marge = (taille_case - rayon_selection) // 2

        x1 = (x * taille_case + marge)+1
        y1 = (y * taille_case + marge)+1
        x2 = x1 + rayon_selection
        y2 = y1 + rayon_selection
        
        self.__canvas.create_oval(x1, y1, x2, y2, fill="", outline=self.dore, width=2 )


    def gererClic(self, event=None, bot=None):
            if event and self.__bot.get() and self.__algorithmes.getJoueur() == 2:
                return
            
            if event:
                x = event.x // self.__taille_case.get()
                y = event.y // self.__taille_case.get()
            if bot:
                x, y = bot

            if self.__action.get() == "Choisir un pion":
                if self.__algorithmes.pionJouable((x,y)):
                    self.dessinerSelection((x, y))
                    self.__selection = (x, y)
                    self.__action.set("Choisir une destination")
                    self.dessinerPossibles((x,y))

            elif self.__action.get() == "Choisir une destination":
                
                if self.__algorithmes.casePossible(self.__selection, (x, y)):
                    if self.__algorithmes._plateau[y][x] == 0:
                        son_deplacement = pygame.mixer.Sound("sons/bruitage/deplacement.wav")
                        son_deplacement.set_volume(1)  
                        son_deplacement.play()
                    else:
                        son_capture = pygame.mixer.Sound("sons/bruitage/capture.wav")
                        son_capture.set_volume(1)  
                        son_capture.play()

                    self.__algorithmes.deplacerPion(self.__selection, (x, y))
                    self.MAJGrille()

                    if self.__algorithmes.rejouer():
                        self.__action.set("Placer un nuage")
                        self.dessinerTirsPossibles((x,y))
                        self.__selection = (x, y)
                    else:
                        self.terminerPartie()

            elif self.__action.get() == "Placer un nuage":
                if self.__algorithmes.tirPossible(self.__selection, (x, y)):
                    self.__algorithmes.placerFleche((x,y))

                    son_nuage = pygame.mixer.Sound("sons/bruitage/nuage.wav")
                    son_nuage.set_volume(0.2)  
                    son_nuage.play()

                    self.MAJGrille()

                    if self.__algorithmes.rejouer():
                        self.__algorithmes.setJoueur()
                        self.__action.set("Choisir un pion")
                        # self.__joueurText.set(f"Joueur : {self.__algorithmes.getJoueur()}")
                        self.MAJJoueurText()


                        if self.__bot.get() and self.__algorithmes.getJoueur() == 2 :
                            self.tourBot()
                    else :
                        self.terminerPartie()


    def tourBot(self):

        pion_bot = self.__algorithmes.getPionBot()
        self.gererClic(bot=pion_bot)

        self.__root.after(750, lambda: self._botMove(pion_bot))
        
    def _botMove(self, pion_bot):
        destination_pion = self.__algorithmes.getPlacementPionBot(pion_bot)
        self.gererClic(bot=destination_pion)

        self.__root.after(750, lambda: self._botFire(destination_pion))

    def _botFire(self, destination_pion):
        destination_fleche = self.__algorithmes.getPlacementNuageBot(destination_pion)
        self.gererClic(bot=destination_fleche)


    def terminerPartie(self):
        son_victoire = pygame.mixer.Sound(self.musiqueGagnant())
        son_victoire.set_volume(0.5)  
        son_victoire.play()
        messagebox.showinfo(parent=self.__root, message=f"Gagnant : {self.quiGagne()}")
        rejouer = messagebox.askyesno(parent=self.__root, message=f"Voulez vous rejouer ?")
        if rejouer:
            self.__algorithmes.setPlateau(self.__algorithmes.initPlateau())
            self.__algorithmes.setJoueur(1)
            self.__action.set("Choisir un pion")
            self.MAJJoueurText()
            self.MAJGrille()
        else : 
            self.__root.quit()

    def quiGagne(self):
        if self.__bot.get() :
            textTemp = " (Ordinateur)"
        else : 
            textTemp = ""

        if self.__algorithmes.getGagnant() == 1:
            gagnant = "Pit"
        else:
            gagnant = f"Pit Maléfique{textTemp}"
        return gagnant
    
    def musiqueGagnant(self):
        if self.__algorithmes.getGagnant() == 1:
            musique = "sons/pit/vc_pit_win02.wav"
        else:
            musique = "sons/darkpit/vc_pitb_win03.wav"
        return musique

    def MAJJoueurText(self):
        nb_joueur = self.__algorithmes.getJoueur()

        if self.__bot.get() :
            textTemp = " (Ordinateur)"
        else : 
            textTemp = ""

        if nb_joueur == 1:
            joueur = "Pit"
        elif nb_joueur == 2:
            joueur = f"Pit Maléfique{textTemp}"
        self.__joueurText.set(f"Joueur : {joueur}")



    def exportPartie(self):
        chemin_fichier = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Fichiers texte", "*.txt")],
        title="Enregistrer le plateau sous..."
        )

        if chemin_fichier :
            with open(chemin_fichier, "w") as f:
                for ligne in self.__algorithmes.getPlateau():
                    temp_ligne = ""
                    for case in ligne :
                        temp_ligne += str(case)
                    f.write(temp_ligne + "\n")

            self.__root.quit()


if __name__ == "__main__":
    Jeu()