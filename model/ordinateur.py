
import random

from model.bateau import (
    NOMBRE_DE_LIGNES,
    NOMBRE_DE_COLONNES
)

from model.jeu import traiter_tir


def voisins_valides(ligne, colonne, deja_tirees):

    candidats = [
        (ligne - 1, colonne),
        (ligne + 1, colonne),
        (ligne, colonne - 1),
        (ligne, colonne + 1)
    ]

    return [
        (r, c)
        for r, c in candidats
        if (
            1 <= r <= NOMBRE_DE_LIGNES
            and 1 <= c <= NOMBRE_DE_COLONNES
            and (r, c) not in deja_tirees
        )
    ]


def cibles_alignees(touches, deja_tirees):

    if len(touches) < 2:
        return []

    lignes = {r for r, c in touches}
    colonnes = {c for r, c in touches}

    cibles = []

    if len(lignes) == 1:
        r = next(iter(lignes))
        colonnes_triees = sorted(c for r, c in touches)

        candidats = [
            (r, colonnes_triees[0] - 1),
            (r, colonnes_triees[-1] + 1)
        ]

    elif len(colonnes) == 1:
        c = next(iter(colonnes))
        lignes_triees = sorted(r for r, c in touches)

        candidats = [
            (lignes_triees[0] - 1, c),
            (lignes_triees[-1] + 1, c)
        ]

    else:
        return []

    for r, c in candidats:
        if (
            1 <= r <= NOMBRE_DE_LIGNES
            and 1 <= c <= NOMBRE_DE_COLONNES
            and (r, c) not in deja_tirees
        ):
            cibles.append((r, c))

    return cibles


def choisir_tir_alignee(tirs_ordinateurs, touches_actives):

    prioritaires = cibles_alignees(
        touches_actives, tirs_ordinateurs
    )

    if prioritaires:
        return prioritaires[0]

    for r, c in reversed(touches_actives):
        voisins = voisins_valides(r, c, tirs_ordinateurs)

        if voisins:
            return voisins[0]

    toutes_cases = [
        (r, c)
        for r in range(1, NOMBRE_DE_LIGNES + 1)
        for c in range(1, NOMBRE_DE_COLONNES + 1)
    ]

    damier = [
        case for case in toutes_cases
        if (
            case not in tirs_ordinateurs
            and (case[0] + case[1]) % 2 == 0
        )
    ]

    if damier:
        return random.choice(damier)

    restantes = [
        case for case in toutes_cases
        if case not in tirs_ordinateurs
    ]

    return random.choice(restantes) if restantes else None


def enregistrer_resultat_tir(
    case, touche, touches_actives,
    tir_ordinateurs, cases_bateau_touche=None
):

    if touche:
        touches_actives.append(case)

        if (
            cases_bateau_touche
            and set(cases_bateau_touche).issubset(
                set(tir_ordinateurs)
            )
        ):
            for cellule in cases_bateau_touche:
                if cellule in touches_actives:
                    touches_actives.remove(cellule)


def tour_ordinateur(
    bateaux_joueur, tir_ordinateurs, touches_actives
):

    case = choisir_tir_alignee(
        tir_ordinateurs, touches_actives
    )

    if case is None:
        return None

    ligne, colonne = case

    resultat = traiter_tir(
        ligne, colonne,
        bateaux_joueur, tir_ordinateurs
    )

    touche = resultat["statut"] in ("touche", "coule")

    enregistrer_resultat_tir(
        case,
        touche,
        touches_actives,
        tir_ordinateurs,
        resultat["cases_bateau"]
    )

    return resultat
