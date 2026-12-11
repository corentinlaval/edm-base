"""
Manager de flux de stations.
"""

import pandas as pd
from config import VILLES, VILLE_SELECTIONNEE, COLONNES, etat_station
from API.gestion_flux import trouver_flux, telecharger_flux
from utils.maths import compter_velos

def charger_stations(adresse_gbfs: str = None) -> pd.DataFrame:
    """
    Renvoie le tableau des stations d'une ville en temps réel, prêt à afficher.
    Sans adresse, on prend la ville choisie dans config.py (VILLE_SELECTIONNEE).
    """

    # Checking de la ville selectionnée
    if adresse_gbfs is None:
        adresse_gbfs = VILLES[VILLE_SELECTIONNEE]

    # Récupération des flux de la ville
    flux = trouver_flux(adresse_gbfs)

    # Téléchargement des deux flux et fusion
    informations = telecharger_flux(flux["station_information"])  # nom, position, capacité
    statuts = telecharger_flux(flux["station_status"])            # vélos, places, état
    stations = informations.merge(statuts, on="station_id", suffixes=("", "_doublon"))

    # Nettoyage des données et sélection des colonnes utiles
    presentes = [c for c in COLONNES if c in stations.columns]
    df = stations[presentes].rename(columns=COLONNES)

    # Identifiant lisible : Vélib' fournit "stationCode", sinon on garde station_id
    if "stationCode" in stations.columns:
        df["id"] = stations["stationCode"]
    df["id"] = df["id"].astype(str)

    # Détail mécaniques / électriques : seulement si la ville le fournit
    if "num_bikes_available_types" in stations.columns:
        types = stations["num_bikes_available_types"]
        df["mecaniques"] = types.apply(compter_velos, type_cherche="mechanical")
        df["electriques"] = types.apply(compter_velos, type_cherche="ebike")

    # Valeurs lisibles : 1/0 -> OUI/NON, date -> vraie date
    for colonne in ["en_service", "retour_possible"]:
        if colonne in df.columns:
            df[colonne] = df[colonne].astype(bool).map({True: "OUI", False: "NON"})
        
    if "maj" in df.columns:
        if pd.api.types.is_numeric_dtype(df["maj"]):   # GBFS 1/2 : secondes depuis 1970
            df["maj"] = pd.to_datetime(df["maj"], unit="s", utc=True)
        else:                                           # GBFS 3 : date écrite en texte
            df["maj"] = pd.to_datetime(df["maj"], utc=True, errors="coerce")
    
    # Nettoyage des fantômes
    avant = len(df)
    df = df.dropna(subset=["nom", "lat", "lon"])
    df = df[df["nom"].astype(str).str.strip() != ""]
    fantomes = (df["capacite"].fillna(0) == 0) & (df["velos"].fillna(0) == 0) & (df["bornettes_libres"].fillna(0) == 0)
    df = df[~fantomes].reset_index(drop=True)
    df.attrs["ignorees"] = avant - len(df)  

    # Remplissage (entre 0 et 1) et état de la station (voir config.py)
    df["remplissage"] = df["velos"] / df["capacite"]
    df.loc[df["capacite"] == 0, "remplissage"] = 0   # évite la division par zéro
    df["remplissage"] = df["remplissage"].fillna(0).clip(0, 1)
    df["etat"] = df["remplissage"].apply(etat_station)

    return df