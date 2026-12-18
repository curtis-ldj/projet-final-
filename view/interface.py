
import pygame 

from controller.controleur import Controleur

from view.grilles import dessiner_grille,  dessiner_les_coordonnees , obtenir_case_cliquee , dessiner_apercu_bateau, dessiner_bateau
from view.boutons import dessiner_boutons , gerer_clic_boutons, dessiner_orientation, gerer_clic_orientation , obtenir_selection , dessiner_bouton_commencer , gerer_clic_commencer


pygame.init()
pygame.mixer.music.load("assets/ost/01. Pirates of the Caribbean Online Theme .mp3")

pygame.mixer.music.set_volume(0.3)

pygame.mixer.music.play(-1)

HAUTEUR =  800
LARGEUR = 1200

# les couleurs du jeu qui vont etre utilisees plus tard 

GRIS = (13, 27, 42)    
VERT = (46, 204, 113)    
BLEU_OCEAN = (52, 152, 219) 
BLANC = (236, 240, 241) 
ROUGE = (231, 76, 60)  
ORANGE_DORE = (255, 165, 0) 

ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))

# Les effets sonores
def charger_son(chemin):
    try:
        return pygame.mixer.Sound(chemin)
    except (pygame.error, FileNotFoundError):
        print("Son introuvable ou impossible a charger :", chemin)
        return None


son_tir = charger_son("assets/ost/dragon-studio-loud-explosion-425457.mp3")
son_impact = charger_son("assets/ost/soundreality-boom-impact-645942.mp3")
chemin_victoire = "assets/ost/02. Caribbean Archipelago.mp3"
chemin_defaite = "assets/ost/01. The Marcus Hedges Trend Orchestra - Title Theme.mp3"

son_fin_joue = False

#  Nos Images
image_accueil = pygame.image.load("assets/images/bateau.jpg").convert_alpha()
image_accueil = pygame.transform.scale(image_accueil, (LARGEUR, HAUTEUR))

image_background = pygame.image.load("assets/images/mer prog (1).jpg").convert()
image_background = pygame.transform.scale(image_background, (LARGEUR, HAUTEUR))

image_victoire = pygame.image.load("assets/images/victoire.jpg").convert_alpha()
image_victoire = pygame.transform.scale(image_victoire, (LARGEUR, HAUTEUR))

image_defaite = pygame.image.load("assets/images/navire coulé défaite.jpg").convert_alpha()
image_defaite = pygame.transform.scale(image_defaite, (LARGEUR, HAUTEUR))

ecran_actuel = "accueil"

bouton_jouer = pygame.Rect(500, 600, 200, 60)
titre = pygame.display.set_caption("BATTLESHIP GAME ")

horloge = pygame.time.Clock()


# Le controleur s'occupe maintenant de communiquer avec notre  modele.
# L'interface garde seulement ce qui concerne l'affichage et les animations.

controleur = Controleur()


# pour lanimation de tir 

animation_tir = False
position_boulet = [0, 0]
destination_boulet = [0, 0]
progression_tir = 0

animation_tir_ordinateur = False
position_boulet_ordinateur = [0, 0]
destination_boulet_ordinateur = [0, 0]
progression_tir_ordinateur = 0

impact_actif = False
position_impact = [0, 0]
temps_impact = 0


# Ces deux variables empechent de lancer plusieurs tirs pendant le tour de l'ordinateur.
# On attend que le projectile du joueur et son impact soient termines avant de jouer le tour adverse.

attente_tour_ordinateur = False
attente_animation_ordinateur = False


# Ces listes servent a choisir la couleur des tirs sur les grilles.
# Le controleur conserve les coordonnees des tirs, tandis que l'interface gere leur apparence.

tirs_reussis = []
tirs_rates = []
tirs_reussis_ordinateur = []
tirs_rates_ordinateur = []

def dessiner_ecran_accueil():

    ecran.blit(image_accueil, (0, 0))

    font_titre = pygame.font.Font(None, 80)
    texte_titre = font_titre.render("BATTLESHIP", True, BLANC)
    ecran.blit(texte_titre, (LARGEUR // 2 - texte_titre.get_width() // 2, 150))

    pygame.draw.rect(ecran, ORANGE_DORE, bouton_jouer, border_radius=10)

    font_bouton = pygame.font.Font(None, 45)
    texte_jouer = font_bouton.render("JOUER", True, GRIS)

    position_texte = texte_jouer.get_rect(center=bouton_jouer.center)
    ecran.blit(texte_jouer, position_texte)  

def dessiner_ecran_fin():

    if controleur.fin_partie == "Victoire !":
        ecran.blit(image_victoire, (0, 0))
    else:
        ecran.blit(image_defaite, (0, 0))

    font_titre = pygame.font.Font(None, 80)

    if controleur.fin_partie == "Victoire !":
        texte = font_titre.render("VICTOIRE !", True, VERT)
    else:
        texte = font_titre.render("DEFAITE !", True, ROUGE)

    rect_titre = texte.get_rect(center=(LARGEUR // 2, 300))
    ecran.blit(texte, rect_titre)


def dessiner_animation_tir():

    global progression_tir, animation_tir
    global impact_actif, position_impact, temps_impact

    if animation_tir:

        x = position_boulet[0] + (destination_boulet[0] - position_boulet[0]) * progression_tir

        y = position_boulet[1] + (destination_boulet[1] - position_boulet[1]) * progression_tir

        position_actuelle = (int(x), int(y))

        # la Trajectoire 
        pygame.draw.line(ecran, BLANC, position_boulet, position_actuelle, 2)

    
        pygame.draw.circle(ecran, ORANGE_DORE, position_actuelle, 7)

        progression_tir += 0.08

        if progression_tir >= 1:

            animation_tir = False
            impact_actif = True
            position_impact = destination_boulet.copy()
            temps_impact = pygame.time.get_ticks()
            if son_impact is not None:
                son_impact.play()

    if impact_actif:

        temps_ecoule = pygame.time.get_ticks() - temps_impact

        if temps_ecoule < 400:

            rayon = 10 + int(temps_ecoule / 20)

            pygame.draw.circle(ecran, BLANC, position_impact, rayon, 2)

            pygame.draw.circle(ecran, ORANGE_DORE, position_impact, rayon // 2, 2)

        else:

            impact_actif = False


def dessiner_animation_tir_ordinateur():

    global progression_tir_ordinateur, animation_tir_ordinateur

    if animation_tir_ordinateur:

        x = position_boulet_ordinateur[0] + (destination_boulet_ordinateur[0] - position_boulet_ordinateur[0]) * progression_tir_ordinateur

        y = position_boulet_ordinateur[1] + (destination_boulet_ordinateur[1] - position_boulet_ordinateur[1]) * progression_tir_ordinateur

        position_actuelle = (int(x), int(y))

        
        pygame.draw.line(ecran, BLANC, position_boulet_ordinateur, position_actuelle, 2)

        
        pygame.draw.circle(ecran, ORANGE_DORE, position_actuelle, 7)

        progression_tir_ordinateur += 0.08

        if progression_tir_ordinateur >= 1:

            animation_tir_ordinateur = False
            if son_impact is not None:
                son_impact.play()


def dessiner_bateaux_coules():

    for bateau in controleur.bateaux_coules_joueur:

        for ligne, colonne in bateau:

            position_x = 100 + (colonne - 1) * 40
            position_y = 200 + (ligne - 1) * 40

            pygame.draw.rect(ecran, ORANGE_DORE , (position_x, position_y, 40, 40), 4)

    for bateau in controleur.bateaux_coules_ordinateur:

        for ligne, colonne in bateau:

            position_x = 700 + (colonne - 1) * 40
            position_y = 200 + (ligne - 1) * 40

            pygame.draw.rect(ecran, ORANGE_DORE , (position_x, position_y, 40, 40), 4) 


def commencer_partie():

    # Le controleur verifie que les cinq bateaux sont bien places avant de lancer la partie.

    global ecran_actuel

    if controleur.commencer_partie():

        ecran_actuel = "jeu"
        print("On commence !")

    else:
        print(controleur.message_statut)


def update_input():

    global animation_tir, position_boulet, destination_boulet, progression_tir
    global attente_tour_ordinateur, ecran_actuel

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.MOUSEBUTTONDOWN:

            if ecran_actuel == "accueil":
                if bouton_jouer.collidepoint(event.pos):
                    ecran_actuel = "placement"

            elif ecran_actuel == "placement" and not controleur.partie_commencee:

                bateau_clique = gerer_clic_boutons(event.pos)
                if bateau_clique is not None:
                    print("Bateau sélectionné :", bateau_clique)
                orientation_cliquee = gerer_clic_orientation(event.pos)
                if orientation_cliquee is not None:
                    print("Orientation choisie :", orientation_cliquee)
                position = event.pos
                case_flotte = obtenir_case_cliquee(position, 100, 200)
                if case_flotte is not None:
                    print("Clic sur ma flotte :", case_flotte)

                    selection = obtenir_selection()
                    nom, longueur, orientation = selection

                    if nom is not None:

                        ligne, colonne = case_flotte

                        # Le controleur verifie les limites de la grille et les chevauchements.
                        # Il remplace aussi l'ancien emplacement si on repositionne le meme bateau.

                        placement = controleur.placer_bateau(nom, ligne, colonne, longueur, orientation)

                        if placement:
                            print(nom, "place !")

                        else:
                            print(controleur.message_statut)

                if gerer_clic_commencer(event.pos):

                    commencer_partie()

            else:

                # On ne permet pas au joueur de tirer tant que le tour precedent n'est pas termine.

                if controleur.fin_partie is None and not attente_tour_ordinateur and not attente_animation_ordinateur and not animation_tir_ordinateur:

                    position = event.pos
                    case_attaque = obtenir_case_cliquee(position, 700, 200)

                    if case_attaque is not None:

                        if case_attaque not in controleur.tirs_joueur and not animation_tir and not impact_actif:

                            ligne, colonne = case_attaque

                            # Le controleur demande au modele si le tir touche, rate ou coule un bateau.

                            resultat = controleur.tirer_joueur(case_attaque)

                            if resultat is not None and resultat["valide"]:

                                position_boulet = [600, 400]

                                destination_boulet = [700 + (colonne - 1) * 40 + 20,   200 + (ligne - 1) * 40 + 20 ]

                                progression_tir = 0
                                animation_tir = True
                                if son_tir is not None:
                                    son_tir.play()

                                # On conserve le resultat pour afficher la bonne couleur sur la grille.

                                if resultat["statut"] == "touche" or resultat["statut"] == "coule":
                                    tirs_reussis.append(case_attaque)
                                else:
                                    tirs_rates.append(case_attaque)

                                attente_tour_ordinateur = True

                                print("Tir effectué :", case_attaque)
                                print(controleur.message_statut)

                            else:
                                print(controleur.message_statut)

    return True


def update_logic():

    global son_fin_joue
    global attente_tour_ordinateur, attente_animation_ordinateur
    global animation_tir_ordinateur, position_boulet_ordinateur
    global destination_boulet_ordinateur, progression_tir_ordinateur

    # Le tour de l'ordinateur commence seulement quand le projectile du joueur
    # et l'effet d'impact ont fini leur animation.

    if attente_tour_ordinateur and not animation_tir and not impact_actif and not attente_animation_ordinateur:

        # Si le joueur vient de gagner, l'ordinateur ne doit plus jouer.

        if controleur.fin_partie is None:

            resultat = controleur.jouer_tour_ordinateur()

            if resultat is not None and resultat["valide"]:

                ligne, colonne = resultat["case"]

                position_boulet_ordinateur = [600, 400]

                destination_boulet_ordinateur = [100 + (colonne - 1) * 40 + 20,   200 + (ligne - 1) * 40 + 20 ]

                progression_tir_ordinateur = 0
                animation_tir_ordinateur = True
                if son_tir is not None:
                    son_tir.play()

                # On garde aussi le resultat du tir adverse pour afficher sa couleur.

                if resultat["statut"] == "touche" or resultat["statut"] == "coule":
                    tirs_reussis_ordinateur.append(resultat["case"])
                else:
                    tirs_rates_ordinateur.append(resultat["case"])

                attente_animation_ordinateur = True

                print(controleur.message_statut)

            else:
                attente_tour_ordinateur = False

        else:
            attente_tour_ordinateur = False

    # Une fois le projectile de l'ordinateur arrive sur la grille, le joueur peut reprendre son tour.

    if attente_animation_ordinateur and not animation_tir_ordinateur:

        attente_animation_ordinateur = False
        attente_tour_ordinateur = False

    if controleur.fin_partie is not None and not animation_tir and not impact_actif and not animation_tir_ordinateur and not son_fin_joue:

        pygame.mixer.music.stop()
        pygame.mixer.music.unload()

        try:
            if controleur.fin_partie == "Victoire !":
                pygame.mixer.music.load(chemin_victoire)
                pygame.mixer.music.set_volume(0.45)
                pygame.mixer.music.play()
                print("SON DE VICTOIRE LANCE")

            else:
                pygame.mixer.music.load(chemin_defaite)
                pygame.mixer.music.set_volume(0.45)
                pygame.mixer.music.play()
                print("SON DE DEFAITE LANCE")

        except pygame.error as erreur:
            print("Erreur lors du lancement du son :", erreur)

        son_fin_joue = True



def render():

    if ecran_actuel == "accueil":
        dessiner_ecran_accueil()
        pygame.display.flip()
        return

    if controleur.fin_partie is not None and not animation_tir and not impact_actif and not animation_tir_ordinateur:
        dessiner_ecran_fin()
        pygame.display.flip()
        return

    ecran.blit(image_background, (0, 0))

    font = pygame.font.Font(None, 25)

    if ecran_actuel == "placement":

        dessiner_boutons(ecran)
        dessiner_orientation(ecran)
        grille_de_la_flotte =  dessiner_grille(ecran, 100, 200, BLANC,epaisseur=2 )
        texte1 = font.render("Ma flotte", True, BLANC)
        grille_attaque =  dessiner_grille(ecran, 700, 200,BLANC, epaisseur=2)
        texte2 = font.render("Grille d'attaque", True, BLANC)
        coordonnees_flotte = dessiner_les_coordonnees(ecran, 100, 200)
        coordonnees_attaque = dessiner_les_coordonnees(ecran, 700, 200)

        ecran.blit(texte1, (250, 140))
        ecran.blit(texte2, (850, 140))

        for bateau in controleur.bateaux_places:

            nom, ligne, colonne, longueur, orientation = bateau

            dessiner_bateau( ecran, ligne, colonne, longueur,  orientation, 100, 200)


        nom, longueur, orientation = obtenir_selection()
        position_souris = pygame.mouse.get_pos()

        case = obtenir_case_cliquee(position_souris, 100, 200)

        if nom is not None and case is not None:

           ligne, colonne = case

           dessiner_apercu_bateau(ecran, ligne, colonne, longueur, orientation, 100, 200)



        dessiner_bouton_commencer(ecran)

    elif ecran_actuel == "jeu":

        texte = font.render("LA PARTIE COMMENCE !", True, VERT)
        ecran.blit(texte, (480, 100))

        grille_de_la_flotte =  dessiner_grille(ecran, 100, 200, BLANC,epaisseur=2 )
        texte1 = font.render("Ma flotte", True, BLANC)
        grille_attaque =  dessiner_grille(ecran, 700, 200,BLANC, epaisseur=2)
        texte2 = font.render("Grille d'attaque", True, BLANC)
        coordonnees_flotte = dessiner_les_coordonnees(ecran, 100, 200)
        coordonnees_attaque = dessiner_les_coordonnees(ecran, 700, 200)

        ecran.blit(texte1, (250, 140))
        ecran.blit(texte2, (850, 140))

        for bateau in controleur.bateaux_places:

            nom, ligne, colonne, longueur, orientation = bateau

            dessiner_bateau( ecran, ligne, colonne, longueur,  orientation, 100, 200)


        for tir in controleur.tirs_joueur:

            ligne, colonne = tir
            position_x = 700 + (colonne - 1) * 40
            position_y = 200 + (ligne - 1) * 40

            if tir in tirs_reussis:
                couleur = ROUGE
            elif tir in tirs_rates:
                couleur = BLEU_OCEAN
            else:
                couleur = BLANC
            pygame.draw.circle(ecran, couleur, (position_x + 20, position_y + 20), 10)


        for tir in controleur.tirs_ordinateurs:

            ligne, colonne = tir
            position_x = 100 + (colonne - 1) * 40
            position_y = 200 + (ligne - 1) * 40

            if tir in tirs_reussis_ordinateur:
                couleur = ROUGE
            elif tir in tirs_rates_ordinateur:
                couleur = BLEU_OCEAN
            else:
                couleur = BLANC

            pygame.draw.circle(ecran, couleur, (position_x + 20, position_y + 20), 10)

        dessiner_bateaux_coules()

          # Pour permettre a lutilisateur de savoir si il touche ou rate enf fonction des couleurs 

        font_legende = pygame.font.Font(None, 25)

        pygame.draw.circle(ecran, ROUGE, (750, 660), 8)
        texte_du_touche = font_legende.render("Touche", True, BLANC)
        ecran.blit(texte_du_touche, (765, 650))

        pygame.draw.circle(ecran, BLANC, (850, 660), 8)
        texte_du_rate = font_legende.render("Rate", True, BLANC)
        ecran.blit(texte_du_rate, (865, 650))

        dessiner_animation_tir()
        dessiner_animation_tir_ordinateur()

    pygame.display.flip()
