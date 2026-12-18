
from model.bateau import (
    NOMBRE_DE_LIGNES,
    NOMBRE_DE_COLONNES,
    cellules_bateau,
    cases_flotte
)


def traiter_tir(ligne, colonne, flotte_cible, historique_tirs):

    if not (
        1 <= ligne <= NOMBRE_DE_LIGNES
        and 1 <= colonne <= NOMBRE_DE_COLONNES
    ):
        return {
            "valide": False,
            "statut": "hors_grille",
            "case": (ligne, colonne),
            "bateau": None,
            "cases_bateau": None
        }

    case = (ligne, colonne)

    if case in historique_tirs:
        return {
            "valide": False,
            "statut": "deja_attaquee",
            "case": case,
            "bateau": None,
            "cases_bateau": None
        }

    historique_tirs.append(case)

    tirs_set = set(historique_tirs)

    for nom, b_ligne, b_colonne, longueur, orientation in flotte_cible:

        coords = cellules_bateau(
            b_ligne, b_colonne, longueur, orientation
        )

        if case in coords:

            est_coule = set(coords).issubset(tirs_set)

            return {
                "valide": True,
                "statut": "coule" if est_coule else "touche",
                "case": case,
                "bateau": nom,
                "cases_bateau": coords if est_coule else None
            }

    return {
        "valide": True,
        "statut": "rate",
        "case": case,
        "bateau": None,
        "cases_bateau": None
    }


def flotte_detruite(flotte, historique_tirs):
    return cases_flotte(flotte).issubset(set(historique_tirs))
