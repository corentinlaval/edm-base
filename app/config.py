"""
Configuration de l'affichage : états, couleurs, libellés, cartes.

Données compréhensibles.
"""

# États des stations 
ETATS = {
    "vide": {
        "libelle": "Vide",
        "couleur": [163, 45, 45],      # rouge foncé
        "description": "Aucun vélo disponible",
    },
    "presque_vide": {
        "libelle": "Presque vide",
        "couleur": [226, 75, 74],      # rouge clair
        "description": "Moins de 15 % de vélos",
    },
    "normale": {
        "libelle": "Normale",
        "couleur": [29, 158, 117],     # vert
        "description": "Entre 15 % et 85 % de vélos",
    },
    "presque_pleine": {
        "libelle": "Presque pleine",
        "couleur": [55, 138, 221],     # bleu clair
        "description": "Plus de 85 % de vélos",
    },
    "pleine": {
        "libelle": "Pleine",
        "couleur": [24, 95, 165],      # bleu foncé
        "description": "Plus aucune place pour rendre un vélo",
    },
}

# Seuils de remplissage (vélos disponibles / capacité)
SEUIL_PRESQUE_VIDE = 0.15
SEUIL_PRESQUE_PLEINE = 0.85

# Etat remplissage (vélos disponibles / capacité)
def etat_station(remplissage: float) -> str:
    """
    Renvoie la clé de l'état (ex. 'presque_vide') selon le taux de remplissage.
    """
    if remplissage == 0:
        return "vide"
    elif remplissage < SEUIL_PRESQUE_VIDE:
        return "presque_vide"
    elif remplissage >= 1:
        return "pleine"
    elif remplissage > SEUIL_PRESQUE_PLEINE:
        return "presque_pleine"
    return "normale"



# Libellés des colonnes (noms courts du code -> texte affiché)
LIBELLES = {
    "nom": "Station",
    "capacite": "Capacité",
    "velos": "Vélos disponibles",
    "mecaniques": "Mécaniques",
    "electriques": "Électriques",
    "bornettes_libres": "Places libres",
    "etat": "État",
    "remplissage": "Remplissage",
}

# Cartes
STYLES_CARTE = {"Clair": "light", "Sombre": "dark", "Routier": "road"}
STYLE_CARTE_ACCUEIL = "Sombre"
STYLE_CARTE_FICHE = "Routier"

# Taille des points : rayon réel en mètres, bornes en pixels à l'écran
POINT = {"rayon_m": 15, "min_px": 3, "max_px": 12}
POINT_FICHE = {"rayon_m": 15, "min_px": 6, "max_px": 20}

# Vues initiales
VUE_METROPOLE = {"zoom": 11}
VUE_STATION = {"zoom": 16}

# API Villes disponibles
VILLES = {
    "Paris (Vélib')": "https://velib-metropole-opendata.smovengo.cloud/opendata/Velib_Metropole/gbfs.json",
    "Saint-Étienne (Vélivert)": "https://gbfs.sigma.fifteen.eu/gbfs/2.2/saint-etienne/en/gbfs.json",
    "Lyon (Vélo'v)": "https://download.data.grandlyon.com/files/rdata/jcd_jcdecaux.jcdvelov/gbfs.json",
    "Marseille (Le Vélo)": "https://api.omega.fifteen.eu/gbfs/2.2/marseille/en/gbfs.json?&key=MjE0ZDNmMGEtNGFkZS00M2FlLWFmMWItZGNhOTZhMWQyYzM2",
    "Montpellier (Vélomagg)": "https://gbfs.theta.fifteen.eu/gbfs/montpellier/gbfs.json",
    "Strasbourg (Vélhop)": "https://gbfs.nextbike.net/maps/gbfs/v2/nextbike_ae/gbfs.json",
}

VILLE_SELECTIONNEE = "Paris (Vélib')"
#VILLE_SELECTIONNEE = "Saint-Étienne (Vélivert)"
#VILLE_SELECTIONNEE = "Lyon (Vélo'v)"
#VILLE_SELECTIONNEE = "Marseille (Le Vélo)"
#VILLE_SELECTIONNEE = "Montpellier (Vélomagg)"
#VILLE_SELECTIONNEE = "Strasbourg (Vélhop)"

# Colonnes à display avec les champs associés
COLONNES = {
    "station_id": "id",
    "name": "nom",
    "lat": "lat",
    "lon": "lon",
    "capacity": "capacite",
    "num_bikes_available": "velos",
    "num_docks_available": "bornettes_libres",
    "is_installed": "en_service",
    "is_returning": "retour_possible",
    "last_reported": "maj",
}

NOM_ETUDIANT = "PRENOM NOM"

# Icônes pages : https://fonts.google.com/icons
ICONE_CARTE = ":material/map:"
ICONE_FICHE = ":material/pin_drop:"
ICONE_DIAGNOSTIC = ":material/settings:"