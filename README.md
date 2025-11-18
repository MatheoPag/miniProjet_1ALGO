
# Jeu de Zamkauskas – Implémentation Python + Tkinter 

## Présentation

Ce projet est une implémentation en Python du jeu de réflexion conçu par Walter Zamkauskas.
Il a été réalisé dans le cadre d’un mini-projet scolaire en binôme. L’objectif était de programmer l’intégralité du jeu tout en respectant une architecture orientée objet et en utilisant exclusivement Tkinter pour l’interface graphique.

Le projet contient deux versions du jeu :
 - Version **classique** (règles originales)
 - Version **variante**, où un pion peut capturer un pion ami ou ennemi en terminant son déplacement sur sa case

## Règles du jeu

Deux joueurs s’affrontent sur un plateau carré de taille variable (6×6, 8×8, 10×10 ou autre).
Chaque joueur dispose d’un certain nombre de pions (rouges ou bleus) placés selon une configuration initiale fournie dans des fichiers texte.

### Déroulement d’un tour

À tour de rôle, un joueur doit :

 1. Sélectionner l’un de ses pions
 2. Déplacer ce pion
     - Horizontalement, verticalement ou en diagonale
     - Sans obstacles entre la case de départ et d’arrivée
     - Sans sauter par-dessus un pion ou une case bloquée
 3. Tirer une flèche depuis la case d’arrivée du pion
     - La flèche suit les mêmes contraintes de trajectoire
     - La case touchée devient définitivement bloquée

### Condition de fin
Un joueur perd la partie lorsqu’il ne peut plus déplacer aucun de ses pions.

## Architecture du projet
Le projet est structuré autour de deux classes principales, conformément aux exigences du sujet :

` algorithmes.py ` contient toute la logique du jeu, sans aucun élément graphique :
 - Gestion du plateau
 - Chargement des configurations (six.txt, huit.txt, dix.txt, …)
 - Tests de validité :
     - Sélection d’un pion
     - Déplacement autorisé
     - Tir de flèche valide
 - Mise à jour du plateau (déplacements, cases bloquées)
 - Détection des coups possibles
 - Condition de victoire
 - Implémentation de la variante avec capture, activable par un paramètre booléen

` jeu.py ` contient la partie graphique, réalisée en Tkinter :
 - Fenêtres, Canvas, widgets et affichage du plateau
 - Sélection des cases à la souris
 - Visualisation de la sélection (entourage du pion)
 - Indication du joueur dont c’est le tour
 - Animation ou sons (si bonus activés)
 - Gestion de la fin de partie (popup, possibilité de rejouer)
 - Choix du type de plateau via un menu ou un explorateur de fichiers

## Bonus implémentés
 - Prévisualisation des coups jouables
 - Sauvegarde/chargement d’une partie
 - Animations visuelles
 - Effets sonores
 - Mode joueur vs ordinateur (bot aléatoire)
 - Graphismes améliorés (images au lieu de dessins Tkinter)

## Licence
Projet réalisé dans un cadre académique.