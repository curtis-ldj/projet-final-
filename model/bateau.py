
import random

NOMBRE_DE_LIGNES = 10
NOMBRE_DE_COLONNES = 10

LONGUEURS_BATEAUX = {
    "Porte-avions": 5,
    "Cuirassé": 4,
    "Croiseur": 3,
    "Sous-marin": 3,
    "Destroyer": 2
}


def cellules_bateau(ligne, colonne, longueur, orientation):
    coords = []

    for i in range(longueur):
        if orientation == "horizontal":
            r = ligne
            c = colonne + i
        else:
            r = ligne + i
            c = colonne

        coords.append((r, c))

    return coords


def placement_valide_flotte(
    ligne, colonne, longueur, orientation,
    flotte_existante, nom_a_remplacer=None
):
    coords = cellules_bateau(
        ligne, colonne, longueur, orientation
    )

    occupees = set()

    for bateau in flotte_existante:
        nom, b_ligne, b_colonne, b_longueur, b_orientation = bateau

        if nom == nom_a_remplacer:
            continue

        occupees.update(
            cellules_bateau(
                b_ligne, b_colonne,
                b_longueur, b_orientation
            )
        )

    for r, c in coords:
        if not (
            1 <= r <= NOMBRE_DE_LIGNES
            and 1 <= c <= NOMBRE_DE_COLONNES
        ):
            return False

        if (r, c) in occupees:
            return False

    return True


def generer_flotte_ordinateur():
    flotte = []

    for nom, longueur in LONGUEURS_BATEAUX.items():
        while True:
            orientation = random.choice(
                ["horizontal", "vertical"]
            )

            ligne = random.randint(1, NOMBRE_DE_LIGNES)
            colonne = random.randint(1, NOMBRE_DE_COLONNES)

            if placement_valide_flotte(
                ligne, colonne, longueur,
                orientation, flotte
            ):
                flotte.append(
                    (nom, ligne, colonne, longueur, orientation)
                )
                break

    return flotte


def cases_flotte(flotte):
    cases = set()

    for bateau in flotte:
        nom, ligne, colonne, longueur, orientation = bateau

        cases.update(
            cellules_bateau(
                ligne, colonne, longueur, orientation
            )
        )

    return cases


def bateau_pour_case(case, flotte):
    for bateau in flotte:
        nom, ligne, colonne, longueur, orientation = bateau

        coords = cellules_bateau(
            ligne, colonne, longueur, orientation
        )

        if case in coords:
            return nom, coords

    return None, None
