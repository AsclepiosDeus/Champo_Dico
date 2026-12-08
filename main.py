#!/usr/bin/env python3
#
# License: MIT
# Copyright © 2026 Anthime Boidin

import random as random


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
    """Recherche toute les occuration d'un titre.

    Parcourt toutes les playlists et renvoie la liste des noms de playlists
    dans lesquelles ce titre apparaît. Si le titre n'est nulle part, elle
    renvoie une liste vide.

    Args:
        biblio: La bibliothèque dans laquelle toutes les informations sont
          stockées.
        titre: Le nom du titre qui est cherché.

    Returns:
        Une liste contenants le nom de toutes les playlists dans lequelles un
        titre est présent, ou une liste vide, si il ne l'est nulle part.
    """
    playlists_concernees: list[str] = []

    for nom_playlist, playlist_data in biblio.items():
        if titre in playlist_data and nom_playlist not in playlists_concernees:
            playlists_concernees.append(nom_playlist)

    return playlists_concernees


def afficher_bibliotheque(biblio: dict[str, list[str]]) -> None:
    """Affiche chaque morceaux dans sa playlist.

    Parcourt le dictionnaire et affiche chaque playlist suivie de ses
      morceaux sous forme de liste à puces.

    Args:
        biblio: La bibliothèque dans laquelle toutes les informations sont
          stockées.

    Returns:
        Rien. Les informations sont directement affichées.
    """
    for playlist_name, playlist_data in biblio.items():
        print(f"Playlist : {playlist_name} ({len(playlist_data)} titres)")
        for titre in playlist_data:
            print(f"  - {titre}")
        print()


def nombre_total_titre(biblio: dict[str, list[str]]) -> int:
    """Renvoie le nombre de morceaux dans la bibliothéque.

    Calcule et renvoie le nombre total de morceaux enregistrés dans toute la
      bibliothèque.

    Args:
        biblio: La bibliothèque dans laquelle toutes les musiques sont
          stockées.

    Returns:
        Le nombre total de morceaux différents enregistré dans toute la
        bibliothéque
    """
    titre_scanné: list[str] = list()
    total_titre: int = 0

    for playlist_name, playlist_data in biblio.items():
        for titre in playlist_data:
            if titre not in titre_scanné:
                total_titre += 1
                titre_scanné.append(titre)

    return total_titre


def playlist_max(biblio: dict[str, list[str]]) -> str:
    """Renvoie le nom de la playlist contenants le plus de morceaux.

    Renvoie le nom de la playlist contenant le plus grand nombre de morceaux. Il
    n'est pas autorisé d’utiliser la fonction max() préenregistrée en Python.

    Args:
        biblio: La bibliothèque dans laquelle toutes les musiques sont
          stockées.

    Returns:
        Le nom de la playlist ayant le plus de morceaux.
    """
    compteur_titre: int = 0
    nom_playlist_maximale: str = str()
    nombre_playlist_maximale: int = 0

    for playlist_name, playlist_data in biblio.items():
        compteur_titre = 0

        for titre in playlist_data:
            compteur_titre += 1

            if compteur_titre > nombre_playlist_maximale:
                nom_playlist_maximale = playlist_name
                nombre_playlist_maximale = compteur_titre

    return nom_playlist_maximale


def generer_mix(biblio: dict[str, list[str]], nb_titre: int) -> list[str]:
    """Renvoie une liste contenant un nombre donné de morceaux.

    Crée et renvoie une nouvelle liste contenant nb_titres choisis au hasard
    parmi toutes les musiques de la bibliothèque.

    Args:
        biblio: La bibliothéque dans laquelle toutes les musiques sont stockées.
        nb_titre: Le nombre de titres voulus dans la nouvelle playlist.

    Returns:
        Une liste contenants les titres choisis aléatoirements.

    Raises:
        ValueError: Si il n'y à pas suffisament de titres pour créer la
        playlist.
    """

    if nombre_total_titre(biblio) < nb_titre:
        raise ValueError(
                "Il n'y à pas suffisaments de titres dans la bibliothèque."
                )

    morceaux: list[str] = list()
    playlist_aleatoire: list[str] = list()

    for playlist_name, playlist_data in biblio.items():
        for titre in playlist_data:
            if titre not in morceaux: morceaux.append(titre)

    for _ in range(nb_titre):
        random_number: int = random.randint(0, len(morceaux)-1)
        playlist_aleatoire.append(morceaux[random_number])
        morceaux.pop(random_number)

    return playlist_aleatoire


def main():
    pass

if __name__ == "__main__":
    main()
