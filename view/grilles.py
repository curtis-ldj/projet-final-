
import pygame



Nombre_de_lignes = 10
Nombre_de_colonnes = 10
Taille_case = 40

VERT = (0, 255, 0)
GRIS = (128, 128, 128)
HAZE_BRUME = (110, 156, 156)
ROUGE = (231, 76, 60) 


def dessiner_grille(ecran, x, y, couleur, epaisseur):

    for ligne in range(Nombre_de_lignes):
        for colonne in range(Nombre_de_colonnes):

            position_x = x + colonne * Taille_case
            position_y = y + ligne * Taille_case

            pygame.draw.rect( ecran,couleur,(position_x, position_y, Taille_case, Taille_case),epaisseur   )

def dessiner_les_coordonnees(ecran, x, y):
    font = pygame.font.Font(None, 25)
    lettres = "ABCDEFGHIJ"

    for colonne in range(Nombre_de_colonnes):
        texte = font.render(str(colonne + 1), True,ROUGE)
        position_x = x + colonne * Taille_case + 15
        ecran.blit(texte, (position_x, y - 25))


    for ligne in range(Nombre_de_lignes):
        texte = font.render(lettres[ligne], True, ROUGE)
        position_y = y + ligne * Taille_case + 12
        ecran.blit(texte, (x - 25, position_y))
        
def obtenir_case_cliquee(position_souris, x, y):

    x_souris, y_souris = position_souris

    largeur_grille = Nombre_de_colonnes * Taille_case
    hauteur_grille = Nombre_de_lignes * Taille_case

    if (x <= x_souris < x + largeur_grille and
        y <= y_souris < y + hauteur_grille):

        colonne = (x_souris - x) // Taille_case
        ligne = (y_souris - y) // Taille_case

        return ligne + 1 , colonne + 1 

    return None

def dessiner_apercu_bateau(ecran, ligne, colonne, longueur, orientation, x, y):
    ligne = ligne - 1
    colonne = colonne - 1

    for i in range(longueur):

        if orientation == "horizontal":
            position_ligne = ligne
            position_colonne = colonne + i

        else:
            position_ligne = ligne + i
            position_colonne = colonne

        if (0 <= position_ligne < Nombre_de_lignes and
            0 <= position_colonne < Nombre_de_colonnes):

            position_x = x + position_colonne * Taille_case
            position_y = y + position_ligne * Taille_case

            pygame.draw.rect( ecran, VERT,  (position_x, position_y, Taille_case, Taille_case), 3)
                           
                          
def dessiner_bateau(ecran, ligne, colonne, longueur, orientation, x, y):

    ligne = ligne - 1
    colonne = colonne - 1

    for i in range(longueur):

        if orientation == "horizontal":
            position_ligne = ligne
            position_colonne = colonne + i
        else:
            position_ligne = ligne + i
            position_colonne = colonne

        if (0 <= position_ligne < Nombre_de_lignes and 0 <= position_colonne < Nombre_de_colonnes):      
            position_x = x + position_colonne * Taille_case
            position_y = y + position_ligne * Taille_case

        pygame.draw.rect( ecran, HAZE_BRUME , (position_x, position_y, Taille_case, Taille_case), 0  )
           
           
                            
              
  