"""
Aiguilleur de l'application : déclaration des pages et construction du menu.
"""

import streamlit as st

from config import VILLE_SELECTIONNEE, ICONE_CARTE, ICONE_FICHE, ICONE_DIAGNOSTIC

st.set_page_config(page_title=f"Explorateur {VILLE_SELECTIONNEE}", page_icon="🚲", layout="wide")

carte = st.Page("vues/Carte.py", title="Carte", icon=ICONE_CARTE, default=True)
fiche = st.Page("vues/Fiche_station.py", title="Fiche station", icon=ICONE_FICHE)
diagnostic = st.Page("vues/Diagnostic.py", title="Diagnostic", icon=ICONE_DIAGNOSTIC)

# On masque le menu automatique pour construire le nôtre
page = st.navigation([carte, fiche, diagnostic], position="hidden")

# Menu du haut de la barre latérale
st.sidebar.page_link(carte, label="Carte", icon=ICONE_CARTE)
st.sidebar.page_link(fiche, label="Fiche station", icon=ICONE_FICHE)
st.sidebar.divider()

# La page choisie s'affiche (et ajoute ses filtres dans la barre latérale)
page.run()

# Tout en bas de la barre latérale
st.sidebar.divider()
st.sidebar.page_link(diagnostic, label="Diagnostic", icon=ICONE_DIAGNOSTIC)
st.markdown(
    """
    <style>
    section[data-testid="stSidebar"] a[href$="Diagnostic"] {
        position: fixed;      /* ne bouge plus quand on fait défiler */
        bottom: 1.5rem;       /* distance au bas de l'écran */
        z-index: 999;         /* passe au-dessus des filtres */
    }
    </style>
    """,
    unsafe_allow_html=True,
)