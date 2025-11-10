from algorithmes import Algorithmes
from tkinter import filedialog
import tkinter as tk
class Jeu:
    def __init__(self):
        self.__taille_case = 30
        self.__root = tk.Tk()
        self.__root.title("Jeu de Walter Zamkauskas")
        self.__root.geometry("800x600")

        self.__taille_case = tk.IntVar(value=30)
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
    
    def importer_fichier(self):
        """Ouvre une boîte de dialogue pour choisir un fichier"""
        file_path = filedialog.askopenfilename(
            title="Importer un plateau",
            filetypes=[("Fichiers texte", "*.txt")]
        )
        if file_path:
            self.__algorithmes = Algorithmes(None, file_path)
            self.page_jeu()

    def lancer_jeu(self, t):
        self.__algorithmes = Algorithmes(t)
        self.page_jeu()

    def page_jeu(self):
        """Crée la page du jeu"""
        self.__w = self.__taille_case.get() * self.__algorithmes._taille_plateau
        self.__h = self.__taille_case.get() * self.__algorithmes._taille_plateau
        self.__canvas = tk.Canvas(self.__jeu_frame)
        self.__canvas.config(width = self.__w, height = self.__h ,highlightthickness=0, bd=0, bg="#000")
        self.__canvas.pack()

        self.__player_label = tk.Label(self.__jeu_frame, text=f"Joueur : {self.__algorithmes._player}")
        self.__player_label.pack(pady=10)
        self.__action = tk.IntVar(value="Select")
        self.__action_label = tk.Label(self.__jeu_frame, textvariable=self.__action)
        self.__action_label.pack()
        
        self.__root.geometry(f"{self.__w+60}x{self.__h+140}")
        self.__menu_frame.pack_forget()
        self.__jeu_frame.pack(padx=30, pady=30)

if __name__ == "__main__":
    Jeu()