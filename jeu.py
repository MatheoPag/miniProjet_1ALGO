from algorithmes import Algorithmes
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from random import choice
from PIL import ImageTk, Image
import time

class Jeu:
    def __init__(self):
        self.__root = tk.Tk()
        self.__root.title("Jeu de Walter Zamkauskas")
        self.__root.geometry("800x600")

        self.dico_couleur = {0 : "#000", 1 : "#FFF", 2 : "#000", 3 : "#BFBFBF"}

        self.__taille_case = tk.IntVar(value=75)
        self.__algorithmes = None

        self.__menu_frame = tk.Frame(self.__root)
        self.__jeu_frame = tk.Frame(self.__root)
        self.page_menu()
        self.__root.mainloop()


    def page_menu(self):
        self.__titre = tk.Label(self.__menu_frame, text="Menu", font=("Arial", 24, "bold"))
        self.__titre.pack(pady=20)
        self.__taille_case_label = tk.Label(self.__menu_frame, text="Taille de case :")
        self.__taille_case_label.pack()
        self.__taille_case_entree = tk.Entry(self.__menu_frame, textvariable=self.__taille_case)
        self.__taille_case_entree.pack(pady=5)

        self.__bot_frame = tk.Frame(self.__menu_frame)
        self.__bot_frame.pack()
        self.__bot = tk.BooleanVar(value=False)
        self.__bot_label = tk.Label(self.__bot_frame, text="Enable bot opponent ?")
        self.__bot_check = tk.Checkbutton(self.__bot_frame, variable=self.__bot)
        self.__bot_label.pack(side="left")
        self.__bot_check.pack(side="right")


        self.__taille_plateau_label = tk.Label(self.__menu_frame, text="Taille du plateau :")
        self.__taille_plateau_label.pack(pady=10)

        self.__colonnes_frame = tk.Frame(self.__menu_frame)
        self.__colonnes_frame.pack(pady=10)

        col_gauche = tk.Frame(self.__colonnes_frame)
        col_gauche.pack(side="left", padx=10)

        col_droite = tk.Frame(self.__colonnes_frame)
        col_droite.pack(side="left", padx=10)
        largeur_btn = 12 

        bouton6 = tk.Button(col_gauche, width=largeur_btn, text="6x6", command=lambda : self.lancer_jeu(6))
        bouton6.pack(pady=3)
        bouton8 = tk.Button(col_droite, width=largeur_btn, text="8x8", command=lambda : self.lancer_jeu(8))
        bouton8.pack(pady=3)
        bouton10 = tk.Button(col_gauche, width=largeur_btn, text="10x10", command=lambda : self.lancer_jeu(10))
        bouton10.pack(pady=3)
        bouton12 = tk.Button(col_droite, width=largeur_btn, text="12x12", command=lambda : self.lancer_jeu(12))
        bouton12.pack(pady=3)
        bouton14 = tk.Button(col_gauche, width=largeur_btn, text="14x14", command=lambda : self.lancer_jeu(14))
        bouton14.pack(pady=3)
        boutonImport = tk.Button(col_droite, width=largeur_btn, text="Import", command=self.importer_fichier)
        boutonImport.pack(pady=3)

        self.__jeu_frame.pack_forget()
        self.__menu_frame.pack()


    def page_jeu(self):
        taille_case = self.__taille_case.get()
        self.__largeur = taille_case * self.__algorithmes.getTaillePlateau()
        self.__hauteur = taille_case * self.__algorithmes.getTaillePlateau()
        self.__rayon = taille_case * 0.75
        self.__canvas = tk.Canvas(self.__jeu_frame)
        self.__canvas.config(width = self.__largeur, height = self.__hauteur ,highlightthickness=1, bd=0, bg="#000")
        self.__canvas.pack()
        self.__canvas.bind("<Button-1>", self.gererClic)
        self.__selection = ()
        
        self.MAJGrille()

        self.__joueurText = tk.StringVar(value=f"Joueur : {self.__algorithmes.getJoueur()}")
        self.__joueur_label = tk.Label(self.__jeu_frame, textvariable=self.__joueurText)
        self.__joueur_label.pack(pady=10)
        self.__action = tk.StringVar(value="Select")
        self.__action_label = tk.Label(self.__jeu_frame, textvariable=self.__action)
        self.__action_label.pack()
        
        boutonImport = tk.Button(self.__jeu_frame, text="Sauvegarder", command=self.exportPartie)
        boutonImport.pack(pady=3)
        
        self.__root.geometry(f"{self.__largeur+60}x{self.__hauteur+160}")
        self.__menu_frame.pack_forget()
        self.__jeu_frame.pack(padx=30, pady=30)


    def importer_fichier(self):
        chemin_fichier = filedialog.askopenfilename(
            title="Importer un plateau",
            filetypes=[("Fichiers texte", "*.txt")]
        )
        if chemin_fichier:
            self.__algorithmes = Algorithmes(None, chemin_fichier)
            self.page_jeu()


    def lancer_jeu(self, t):
        self.__algorithmes = Algorithmes(t)
        self.page_jeu()


    def MAJGrille(self):
        taille_case = self.__taille_case.get()
        self.images_cache = []
        for ligne in range(self.__algorithmes.getTaillePlateau()):
            for col in range(self.__algorithmes.getTaillePlateau()):
                case = self.__algorithmes.getPlateau((col, ligne))

                start_r = (col*taille_case, ligne*taille_case)
                end_r = (start_r[0]+taille_case, start_r[1]+taille_case)
                self.__canvas.create_rectangle(start_r[0], start_r[1], end_r[0], end_r[1], fill="#84b6f4", outline="#787878")
                
                if case in [1, 2]: 
                    centre_x = start_r[0] + taille_case / 2
                    centre_y = start_r[1] + taille_case / 2
                    dico_chemin = {1: "images/logo-bow.svg", 2:"images/head-darkpit.png"}
                    image = Image.open(dico_chemin[case]).resize((taille_case - 4, taille_case - 4)) 
                    img_tk = ImageTk.PhotoImage(image)
                    self.images_cache.append(img_tk)
                    self.__canvas.create_image(
                        centre_x, centre_y,
                        image=img_tk,
                        anchor="center"
                    )
                    # marge = (taille_case - self.__rayon) / 2
                    # start_c = (col*taille_case+marge , ligne*taille_case+marge)
                    # end_c = (start_c[0]+self.__rayon, start_c[1]+self.__rayon)
                    # self.__canvas.create_oval(start_c[0], start_c[1], end_c[0], end_c[1], fill=self.dico_couleur[case], outline="")

                    # self.img = ImageTk.PhotoImage(Image.open("images/body-darkpit.png").resize((taille_case, taille_case)))
                    # self.__canvas.create_image(start_c[0]+taille_case/2, start_c[1]+taille_case/2, image=self.img)

                if case == 3:
                    marge = 6
                    start_x = start_r[0] + marge, start_r[1] + marge
                    end_x = start_r[0] + taille_case - marge, start_r[1] + taille_case - marge
                    self.__canvas.create_line(start_x[0], start_x[1], end_x[0], end_x[1], fill="#288B00", width=2)
                    self.__canvas.create_line(start_x[0], end_x[1], end_x[0], start_x[1], fill="#288B00", width=2)


    def dessinerPossibles(self, coordonnees):
        self.__canvas.delete("possible")
        x, y = coordonnees
        liste = self.__algorithmes.getCasesPossibles(coordonnees)
        taille_case = self.__taille_case.get()
        marge = self.__taille_case.get()*0.65
        for case in liste:
            x = case[0] * taille_case
            y = case[1] * taille_case

            x1, y1 = x + marge, y + marge
            x2, y2 = x + taille_case - marge, y + taille_case - marge

            if self.__action.get() == "Move":
                self.__canvas.create_oval(x1, y1, x2, y2, fill="#818181", outline='', tags="possible")
            elif self.__action.get() == "Fire":
                if self.__algorithmes._joueur == 1:
                    couleur = '#4191c3'
                elif self.__algorithmes._joueur == 2:
                    couleur = '#683f8f'
                self.__canvas.create_oval(x1, y1, x2, y2, fill=couleur, outline='', tags="possible")


    def dessinerSelection(self, coordonnees):
        x, y = coordonnees
        taille_case = self.__taille_case.get()
        case = self.__algorithmes.getPlateau((x,y))
        x1 = x * taille_case
        y1 = y * taille_case
        marge = (taille_case - self.__rayon) / 2
        self.__canvas.create_rectangle(x1, y1, x1 + taille_case, y1 + taille_case, fill="", outline="red", width=3 )


    def gererClic(self, event=None, bot=None):
            if event and self.__bot.get() and self.__algorithmes.getJoueur() == 2:
                return
            
            if event:
                x = event.x // self.__taille_case.get()
                y = event.y // self.__taille_case.get()
            if bot:
                x, y = bot

            if self.__action.get() == "Select":
                if self.__algorithmes.pionJouable((x,y)):
                    self.dessinerSelection((x, y))
                    self.__selection = (x, y)
                    self.__action.set("Move")
                    self.dessinerPossibles((x,y))

            elif self.__action.get() == "Move":
                if self.__algorithmes.pionJouable((x,y)):
                    self.MAJGrille()
                    self.dessinerSelection((x, y))
                    self.__selection = (x, y)
                    self.dessinerPossibles((x,y))
                    return 
                
                if self.__algorithmes.casePossible(self.__selection, (x, y)):
                    self.__algorithmes.deplacerPion(self.__selection, (x, y))
                    self.MAJGrille()
                    self.__action.set("Fire")
                    self.dessinerPossibles((x,y))
                    self.__selection = (x, y)

            elif self.__action.get() == "Fire":
                if self.__algorithmes.casePossible(self.__selection, (x, y)):
                    self.__algorithmes.placerFleche((x,y))
                    self.MAJGrille()
                    if self.__algorithmes.rejouer():
                        self.__algorithmes.setJoueur()
                        self.__action.set("Select")
                        self.__joueurText.set(f"Joueur : {self.__algorithmes.getJoueur()}")

                        if self.__bot.get() and self.__algorithmes.getJoueur() == 2 :
                            self.tourBot()
                    else :
                        self.terminerPartie()


    def tourBot(self):        
        # select 
        pion_bot = self.__algorithmes.getPionBot()
        self.gererClic(bot=pion_bot)

        # move 
        destination_pion = self.__algorithmes.getPlacementBot(pion_bot)
        self.gererClic(bot=destination_pion)

        # fire 
        destination_fleche = self.__algorithmes.getPlacementBot(destination_pion)
        self.gererClic(bot=destination_fleche)


    def terminerPartie(self):
        messagebox.showinfo(parent=self.__root, message=f"Gagnant : {self.__algorithmes.getGagnant()}")
        rejouer = messagebox.askyesno(parent=self.__root, message=f"Voulez vous rejouer ?")
        if rejouer:
            self.__algorithmes.setPlateau(self.__algorithmes.initPlateau())
            self.__algorithmes.setJoueur(1)
            self.__action.set("Select")
            self.__joueurText.set(f"Joueur : {self.__algorithmes.getJoueur()}")

            self.MAJGrille()
        else : 
            self.__root.quit()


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