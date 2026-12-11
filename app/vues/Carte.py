"""
Page d'accueil : carte des stations Vélib' avec filtres.
"""

import pydeck as pdk
import streamlit as st

from config import (ETATS, LIBELLES, POINT, STYLES_CARTE, STYLE_CARTE_ACCUEIL, VUE_METROPOLE, VILLE_SELECTIONNEE, NOM_ETUDIANT)
from API.manager_flux import charger_stations

st.title(f"Explorateur {VILLE_SELECTIONNEE}")
st.caption(f"Projet EDM - {NOM_ETUDIANT}")


@st.cache_data(ttl=60)  # au plus un appel à l'API par minute
def donnees():
    return charger_stations()


df = donnees()

# Barre latérale : filtres et affichage
st.sidebar.header("Filtres")
recherche = st.sidebar.text_input("Nom de station contient…")
etats = st.sidebar.multiselect(
    "État", list(ETATS), default=list(ETATS),
    format_func=lambda e: ETATS[e]["libelle"],
)

vue = df[df["etat"].isin(etats)]
if recherche:
    vue = vue[vue["nom"].str.contains(recherche, case=False, na=False)]

# Indicateurs
c1, c2, c3, c4 = st.columns(4)
c1.metric("Stations affichées", len(vue))
c2.metric("Vélos disponibles", int(vue["velos"].sum()))
c3.metric("Vides ou presque", int(vue["etat"].isin(["vide", "presque_vide"]).sum()))
c4.metric("Pleines ou presque", int(vue["etat"].isin(["pleine", "presque_pleine"]).sum()))

# Carte
if vue.empty:
    st.warning("Aucune station ne correspond aux filtres.")
    st.stop()

carte = vue.assign(
    couleur=vue["etat"].map(lambda e: ETATS[e]["couleur"]),
    etat_libelle=vue["etat"].map(lambda e: ETATS[e]["libelle"]),
    pct=(vue["remplissage"] * 100).round().astype(int),
)

couche = pdk.Layer(
    "ScatterplotLayer",
    data=carte,
    get_position="[lon, lat]",
    get_fill_color="couleur",
    get_radius=POINT["rayon_m"],
    radius_min_pixels=POINT["min_px"],
    radius_max_pixels=POINT["max_px"],
    pickable=True,
)

vue_initiale = pdk.ViewState(
    latitude=carte["lat"].mean(),
    longitude=carte["lon"].mean(),
    zoom=VUE_METROPOLE["zoom"],
)

st.pydeck_chart(
    pdk.Deck(
        map_provider="carto",
        map_style=STYLES_CARTE[STYLE_CARTE_ACCUEIL],
        layers=[couche],
        initial_view_state=vue_initiale,
        tooltip={"text": "{nom}\n{etat_libelle} · {velos} vélos / {capacite} places ({pct} %)"},
    )
)

# Légende
legende = " | ".join(
    f"<span style='color:rgb{tuple(e['couleur'])}'>●</span> {e['libelle']}"
    for e in ETATS.values()
)
st.markdown(legende,
            unsafe_allow_html=True)

# Tableau
tableau = vue.assign(etat=vue["etat"].map(lambda e: ETATS[e]["libelle"]))
st.dataframe(
    tableau[[c for c in LIBELLES if c in tableau]].rename(columns=LIBELLES),
    use_container_width=True,
    hide_index=True,
)