from algorithmes import Algorithmes
import tkinter as tk
class Jeu:
    def __init__(self):
        self.__taille_case = 30
        self.__algorithmes = Algorithmes() 
        self.__root = tk.Tk()
        