"""
Gestion des flux GBFS (General Bikeshare Feed Specification) pour les villes.
"""

import pandas as pd
import requests

# Récupération des flux d'une ville
def trouver_flux(adresse_gbfs: str) -> dict:
    """
    Lit gbfs.json et renvoie {nom du flux: adresse}.
    Exemple de résultat : {"station_status": "https://.../station_status.json", ...}
    """
    reponse = requests.get(adresse_gbfs, timeout=10)
    reponse.raise_for_status()
    data = reponse.json()["data"]

    # GBFS 1.x et 2.x rangent les flux par langue : {"fr": {"feeds": [...]}}
    # GBFS 3.x les met directement : {"feeds": [...]}
    if "feeds" not in data:
        data = next(iter(data.values()))  # on prend la première langue disponible

    return {flux["name"]: flux["url"] for flux in data["feeds"]}

# Téléchargement d'un flux et conversion en DataFrame
def telecharger_flux(adresse: str) -> pd.DataFrame:
    """
    Télécharge un flux et renvoie la liste des stations sous forme de tableau.
    """
    reponse = requests.get(adresse, timeout=10)
    reponse.raise_for_status()
    return pd.DataFrame(reponse.json()["data"]["stations"])
