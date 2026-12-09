#!/usr/bin/env python3
#
# License: MIT
# Copyright © 2026 Anthime Boidin

import random


def creer_playlist(biblio: dict[str, list[str]], nom_playlist: str) -> None:
    """Crée une nouvelle playlist.

    Ajoute une nouvelle clé associée à une liste vide uniquement si le nom
    n'existe pas déjà.

    Args:
        biblio: La bibliothèque dans laquelle la nouvelle playlist sera écrite.
        nom_playlist: Le nom de la nouvelle playlist.

    Returns:
        Rien. Modifie directement la bibliothèque concernée.
    """
    if nom_playlist not in biblio:
        biblio[nom_playlist] = []


def ajouter_musique(
    biblio: dict[str, list[str]],
    nom_playlist: str,
    titre: str
) -> None:
    """Ajoute une nouvelle musique dans une playlist donnée.

    Ajoute le titre à la liste correspondante. La fonction vérifie que la
    playlist existe et que la musique n'y est pas déjà présente avant de
    l'ajouter.

    Args:
        biblio: La bibliothèque dans laquelle la playlist et la musique seront
          écrits.
        nom_playlist: Le nom de la playlist dans laquelle le titre sera rajouté.
        titre: Le nom du titre qui sera rajouté dans la playlist.

    Returns:
        Rien. Modifie directement la bibliothèque concernée.

    Raises:
        KeyError: Si la playlist n'existe pas dans la bibliothèque.
        ValueError: Si le titre existe déjà dans la playlist.
    """
    if nom_playlist not in biblio:
        raise KeyError(
            f"La playlist {nom_playlist!r} n'existe pas."
        )
    if titre in biblio[nom_playlist]:
        raise ValueError(
            f"Le titre {titre!r} existe déjà dans la playlist "
            f"{nom_playlist!r}."
        )

    biblio[nom_playlist].append(titre)


def supprimer_musique(
    biblio: dict[str, list[str]],
    nom_playlist: str,
    titre: str
) -> None:
    """Supprime une musique d'une playlist donnée.

    Supprime le titre dans la liste correspondante.

    Args:
        biblio: La bibliothèque dans laquelle la playlist et la musique sont
          écrits.
        nom_playlist: Le nom de la playlist dans laquelle le titre sera
          supprimé.
        titre: Le nom du titre qui sera supprimé dans la playlist.

    Returns:
        Rien. Modifie directement la bibliothèque concernée.
    """
    biblio[nom_playlist].remove(titre)


def rechercher_musique(biblio: dict[str, list[str]], titre: str) -> list[str]:
    """Recherche toute les occurrances d'un titre.

    Parcourt toutes les playlists et renvoie la liste des noms de playlists
    dans lesquelles ce titre apparaît. Si le titre n'est nulle part, elle
    renvoie une liste vide.

    Args:
        biblio: La bibliothèque dans laquelle toutes les informations sont
          stockées.
        titre: Le nom du titre qui est cherché.

    Returns:
        Une liste contenant le nom de toutes les playlists dans lesquelles un
        titre est présent, ou une liste vide, s'il ne l'est nulle part.
    """
    playlists_concernees: list[str] = []

    for nom_playlist, titres in biblio.items():
        if titre in titres and nom_playlist not in playlists_concernees:
            playlists_concernees.append(nom_playlist)

    return playlists_concernees


def afficher_bibliotheque(biblio: dict[str, list[str]]) -> None:
    """Affiche chaque morceau dans sa playlist.

    Parcourt le dictionnaire et affiche chaque playlist suivie de ses
    morceaux sous forme de liste à puces.

    Args:
        biblio: La bibliothèque dans laquelle toutes les informations sont
          stockées.

    Returns:
        Rien. Les informations sont directement affichées.
    """
    for nom_playlist, titres in biblio.items():
        print(f"Playlist : {nom_playlist} ({len(titres)} titres)")
        for titre in titres:
            print(f"  - {titre}")
        print()


def nombre_total_titres(biblio: dict[str, list[str]]) -> int:
    """Renvoie le nombre de morceaux dans la bibliothèque.

    Calcule et renvoie le nombre total de morceaux enregistrés dans toute la
      bibliothèque.

    Args:
        biblio: La bibliothèque dans laquelle toutes les musiques sont
          stockées.

    Returns:
        Le nombre total de morceaux différents enregistrés dans toute la
        bibliothèque
    """
    titres_scanne: list[str] = list()
    total_titres: int = 0

    for nom_playlist, titres in biblio.items():
        for titre in titres:
            if titre not in titres_scanne:
                total_titres += 1
                titres_scanne.append(titre)

    return total_titres


def playlist_max(biblio: dict[str, list[str]]) -> str:
    """Renvoie le nom de la playlist contenant le plus de morceaux.

    Args:
        biblio: La bibliothèque dans laquelle toutes les musiques sont
          stockées.

    Returns:
        Le nom de la playlist ayant le plus de morceaux.
    """
    compteur_titre: int = 0
    nom_playlist_maximale: str = str()
    nombre_playlist_maximale: int = 0

    for nom_playlist, titres in biblio.items():
        compteur_titre = 0

        for titre in titres:
            compteur_titre += 1

            if compteur_titre > nombre_playlist_maximale:
                nom_playlist_maximale = nom_playlist
                nombre_playlist_maximale = compteur_titre

    return nom_playlist_maximale


def generer_mix(biblio: dict[str, list[str]], nb_titres: int) -> list[str]:
    """Renvoie une liste contenant un nombre donné de morceaux.

    Crée et renvoie une nouvelle liste contenant nb_titres choisis au hasard
    parmi toutes les musiques de la bibliothèque.

    Args:
        biblio: La bibliothèque dans laquelle toutes les musiques sont stockées.
        nb_titres: Le nombre de titres voulus dans la nouvelle playlist.

    Returns:
        Une liste contenant les titres choisis aléatoirements.

    Raises:
        ValueError: Si il n'y à pas suffisament de titres pour créer la
        playlist.
    """
    if nombre_total_titres(biblio) < nb_titres:
        raise ValueError(
            "Il n'y à pas assez de titres dans la bibliothèque."
        )

    morceaux: list[str] = list()
    playlist_aleatoire: list[str] = list()

    for nom_playlist, titres in biblio.items():
        for titre in titres:
            if titre not in morceaux:
                morceaux.append(titre)

    for _ in range(nb_titres):
        random_number: int = random.randint(0, len(morceaux) - 1)
        playlist_aleatoire.append(morceaux[random_number])
        morceaux.pop(random_number)

    return playlist_aleatoire


def main():
    # Dictionnaire définit ici selont les régles du pyguide, se réferrer à :
    # https://google.github.io/styleguide/pyguide.html

    bibliotheque: dict[str, list[str]] = {
        "GTA Non-Stop-Pop FM": [
            "Scandalous (Stargate Radio Mix)",
            "Dai Dai",
            "Gimme More",
            "Glamourus",
            "Only Girl (In The World)",
            "With Every Heartbeat",
            "Don't Wana Fall in Love",
            "Music Sounds Better With You Stardust (Radio Edit)",
        ],

        "Gaming Mode": [
            "Un monde à l'autre",
            "Dai Dai",
            "What You Want",
            "Enemy (from the series Arcane League of Legends)",
            "Stateside + Zara Larsson",
            "M.I.A (VALORANT Game Changers Version)",
            "melodrama",
        ],

        "100% Imagine Dragons": [
            "Bad Liar",
            "Enemy (from the series Arcane League of Legends)",
            "Natural",
            "Wrecked",
            "Sharks",
            "Birds",
            "Next To Me",
            "Warriors",
        ],

        "Favorite Tracks": [
            "Midnight City",
            "Fights",
            "Dai Dai",
            "Basement Jazz",
            "Love You Better",
            "Halland",
            "Baba Yetu (Civilization IV)",
            "Wrecked",
            "Valse di Fantastica",
            "One Right Now",
        ],
    }
    
    # TODO: Subdivision en fonctions
    # Méchanisme principal mis ici car le "programme principal" est la fonction
    # main() et qu'il est demandé d'écrire dedans. -> Déplacement si possible
    #   dans une fonction.

    # 1. Menu

    print("=== MENU APPLICATION MUSIQUE ===")
    print("1. Afficher toute la bibliothèque")
    print("2. Créer une nouvelle playlist")
    print("3. Ajouter une musique à une playlist")
    print("4. Supprimer une musique d'une playlist")
    print("5. Rechercher une musique")
    print("6. Afficher les statistiques")
    print("7. Générer un mix aléatoire")

    print()

    # 2. Choix

    # TODO: Néssecite de l'error handeling dans touts les inputs et une boucle
    #         pour while le menu (si autorisé)

    choix_utilisateur: int = int(input("Choix :: "))

    if choix_utilisateur == 1:
        print()
        afficher_bibliotheque(bibliotheque)

    elif choix_utilisateur == 2:
        print()
        creer_playlist(bibliotheque, str(input("Nom de la playlist :: ")))

    elif choix_utilisateur == 3:
        print()
        ajouter_musique( # TODO: Néssecite de l'error handeling, voir docstring. 
            bibliotheque,
            str(input("Nom de la playlist :: ")),
            str(input("Titre du morceau :: ")),
        )

    elif choix_utilisateur == 4:
        print()
        supprimer_musique(
            bibliotheque,
            str(input("Nom de la playlist :: ")),
            str(input("Titre du morceau :: ")),
        )

    elif choix_utilisateur == 5:
        print()
        resultats: list[str] = rechercher_musique(
                                   bibliotheque,
                                   str(input("Titre du morceau :: "))
                               )
        
        for resultat in resultats:
            print(f" - {resultat}")

    elif choix_utilisateur == 6:
        print()
        print(
            f"Il y a {nombre_total_titres(bibliotheque)} titres différents dans"
            f" la bibliothèque, {len(bibliotheque.keys())} playlist et la "
            f"playlist avec le plus de titres est {playlist_max(bibliotheque)}."
        )

    elif choix_utilisateur == 7:
        longeur_playlist: int = int(input("Nombre de titres :: "))
        playlist: list[str] = generer_mix( bibliotheque, longeur_playlist )
        # TODO: Néssecite de l'error handeling, voir docstring. 

        print()
        print(f"Mix Aléatoire : ({longeur_playlist} titres)")
        for titre in playlist:
            print(f"  - {titre}")


if __name__ == "__main__":
    main()
