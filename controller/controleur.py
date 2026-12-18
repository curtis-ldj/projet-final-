
from model.bateau import (
    LONGUEURS_BATEAUX,
    placement_valide_flotte,
    generer_flotte_ordinateur,
    cases_flotte
)

from model.jeu import (
    traiter_tir,
    flotte_detruite
)

from model.ordinateur import tour_ordinateur


class Controleur:

    def __init__(self):

        self.bateaux_places = []
        self.bateaux_ordinateur = []

        self.tirs_joueur = []
        self.tirs_ordinateurs = []

        self.touches_actives = []

        self.bateaux_coules_joueur = []
        self.bateaux_coules_ordinateur = []

        self.partie_commencee = False
        self.fin_partie = None

        self.message_statut = "Place tes cinq bateaux."

        self.dernier_resultat_joueur = None
        self.dernier_resultat_ordinateur = None

    def placer_bateau(
        self, nom, ligne, colonne, longueur, orientation
    ):

        if self.partie_commencee:
            return False

        if nom not in LONGUEURS_BATEAUX:
            return False

        if longueur != LONGUEURS_BATEAUX[nom]:
            return False

        valide = placement_valide_flotte(
            ligne,
            colonne,
            longueur,
            orientation,
            self.bateaux_places,
            nom
        )

        if not valide:
            self.message_statut = "Placement invalide !"
            return False

        # Remplacer l'ancien emplacement si nécessaire.
        self.bateaux_places = [
            bateau for bateau in self.bateaux_places
            if bateau[0] != nom
        ]

        self.bateaux_places.append(
            (nom, ligne, colonne, longueur, orientation)
        )

        self.message_statut = f"{nom} placé !"

        return True

    def commencer_partie(self):

        if self.partie_commencee:
            return False

        noms_places = [
            bateau[0] for bateau in self.bateaux_places
        ]

        if (
            len(noms_places) != 5
            or len(set(noms_places)) != 5
            or set(noms_places) != set(LONGUEURS_BATEAUX)
        ):
            self.message_statut = "Place tes cinq bateaux !"
            return False

        self.bateaux_ordinateur = generer_flotte_ordinateur()

        self.partie_commencee = True
        self.message_statut = "La partie commence !"

        return True

    def tirer_joueur(self, case):

        if not self.partie_commencee or self.fin_partie is not None:
            return None

        ligne, colonne = case

        resultat = traiter_tir(
            ligne,
            colonne,
            self.bateaux_ordinateur,
            self.tirs_joueur
        )

        self.dernier_resultat_joueur = resultat

        if not resultat["valide"]:
            self.message_statut = "Case déjà attaquée !"
            return resultat

        if resultat["statut"] == "touche":
            self.message_statut = f"Touché en {case} !"

        elif resultat["statut"] == "rate":
            self.message_statut = f"Manqué en {case}."

        elif resultat["statut"] == "coule":
            self.message_statut = (
                f"Navire ennemi coulé : {resultat['bateau']} !"
            )

            self.bateaux_coules_ordinateur.append(
                resultat["cases_bateau"]
            )

        if flotte_detruite(
            self.bateaux_ordinateur,
            self.tirs_joueur
        ):
            self.fin_partie = "Victoire !"
            self.message_statut = "Tu as gagné la bataille !"

        return resultat

    def jouer_tour_ordinateur(self):

        if not self.partie_commencee or self.fin_partie is not None:
            return None

        resultat = tour_ordinateur(
            self.bateaux_places,
            self.tirs_ordinateurs,
            self.touches_actives
        )

        if resultat is None:
            return None

        self.dernier_resultat_ordinateur = resultat

        if resultat["statut"] == "touche":
            self.message_statut = (
                f"L'ordinateur touche en {resultat['case']} !"
            )

        elif resultat["statut"] == "rate":
            self.message_statut = (
                f"L'ordinateur rate en {resultat['case']}."
            )

        elif resultat["statut"] == "coule":
            self.message_statut = (
                f"L'ordinateur a coulé ton {resultat['bateau']} !"
            )

            self.bateaux_coules_joueur.append(
                resultat["cases_bateau"]
            )

        if flotte_detruite(
            self.bateaux_places,
            self.tirs_ordinateurs
        ):
            self.fin_partie = "Défaite !"
            self.message_statut = "Ta flotte a été détruite !"

        return resultat
