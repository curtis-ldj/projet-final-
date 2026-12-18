import pygame

# Les dimensions des boutons
LARGEUR_BOUTON = 110
HAUTEUR_BOUTON = 35

# Les couleurs
BLEU = (52, 152, 219)
VERT = (46, 204, 113)
BLANC = (236, 240, 241)

# Les 5 bateaux et la longeur de chaque
bateaux = {
    "Porte-avions": 5,
    "Cuirassé": 4,
    "Sous-marin": 3,
    "Croiseur": 3,
    "Destroyer": 2
}

bateau_selectionne = None
orientation = "horizontal"


def dessiner_boutons(ecran):

    font = pygame.font.Font(None, 22)

    x = 55.5
    y = 50

    for nom, longueur in bateaux.items():

        rectangle = pygame.Rect(x, y, LARGEUR_BOUTON, HAUTEUR_BOUTON)

        if nom == bateau_selectionne:
            couleur = VERT
        else:
            couleur = BLEU

        pygame.draw.rect(ecran, couleur, rectangle, border_radius=8)

        texte = font.render(nom + " (" + str(longueur) + ")", True, BLANC)

        position_texte = texte.get_rect(center=rectangle.center)

        ecran.blit(texte, position_texte)

        x = x + LARGEUR_BOUTON + 7.5

def gerer_clic_boutons(position_souris):

    global bateau_selectionne

    x = 55.5
    y = 50

    for nom, longueur in bateaux.items():

        rectangle = pygame.Rect(x, y, LARGEUR_BOUTON, HAUTEUR_BOUTON)

        if rectangle.collidepoint(position_souris):
            bateau_selectionne = nom
            return nom

        x = x + LARGEUR_BOUTON + 7.5

    return None        

def dessiner_orientation(ecran):

    font = pygame.font.Font(None, 25)

    bouton_horizontal = pygame.Rect( 55.5, 100, 110, 35)
    bouton_vertical = pygame.Rect(215, 100, 110, 35)

    if orientation == "horizontal":
        couleur1 = VERT
    else:
        couleur1 = BLEU

    pygame.draw.rect(ecran, couleur1, bouton_horizontal, border_radius=8)

    texte1 = font.render("Horizontal", True, BLANC)
    ecran.blit(texte1, texte1.get_rect(center=bouton_horizontal.center))

    if orientation == "vertical":
        couleur2 = VERT
    else:
        couleur2 = BLEU

    pygame.draw.rect(ecran, couleur2, bouton_vertical, border_radius=8)

    texte2 = font.render("Vertical", True, BLANC)
    ecran.blit(texte2, texte2.get_rect(center=bouton_vertical.center))

def gerer_clic_orientation(position_souris):
    global orientation
    bouton_horizontal = pygame.Rect( 55.5, 100, 110, 35)
    bouton_vertical = pygame.Rect(215, 100, 110, 35)

    if bouton_horizontal.collidepoint(position_souris):
        orientation = "horizontal"
        return orientation

    if bouton_vertical.collidepoint(position_souris):
        orientation = "vertical"
        return orientation

    return None    
def obtenir_selection():

    if bateau_selectionne is None:
        return None, None, orientation

    longueur = bateaux[bateau_selectionne]

    return bateau_selectionne, longueur, orientation


def dessiner_bouton_commencer(ecran):

    font = pygame.font.Font(None, 30)

    bouton = pygame.Rect(300, 680, 720, 50)

    pygame.draw.rect(ecran, VERT, bouton, border_radius=10)

    texte = font.render("COMMENCER", True, BLANC)

    ecran.blit(texte, texte.get_rect(center=bouton.center))

def gerer_clic_commencer(position_souris):
    bouton = pygame.Rect(520, 680, 160, 50)

    if bouton.collidepoint(position_souris):
        return True

    return False    