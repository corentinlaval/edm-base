"""
Fiche d'information d'une station.
"""
import pydeck as pdk
import streamlit as st

from config import ETATS, POINT_FICHE, STYLES_CARTE, STYLE_CARTE_FICHE, VUE_STATION
from API.manager_flux import charger_stations


st.title("Fiche station")


@st.cache_data(ttl=60)
def donnees():
    return charger_stations()


df = donnees()

nom = st.selectbox("Choisir une station", sorted(df["nom"]))
s = df[df["nom"] == nom].iloc[0]
etat = ETATS[s["etat"]]

# En-tête
st.subheader(s["nom"])
legende = f"Identifiant {s['id']}"
if "maj" in df.columns:
    maj = s["maj"].tz_convert("Europe/Paris")
    legende += f" · mise à jour le {maj:%d/%m/%Y à %H:%M}"
st.caption(legende)

# Indicateurs
indicateurs = [("Vélos disponibles", f"{s['velos']} / {s['capacite']}")]
if "mecaniques" in df.columns:
    indicateurs.append(("Mécaniques", int(s["mecaniques"])))
if "electriques" in df.columns:
    indicateurs.append(("Électriques", int(s["electriques"])))
indicateurs.append(("Places libres", int(s["bornettes_libres"])))

for colonne, (titre, valeur) in zip(st.columns(len(indicateurs)), indicateurs):
    colonne.metric(titre, valeur)

st.progress(
    float(s["remplissage"]),
    text=f"Remplissage : {s['remplissage']:.0%} ({etat['libelle']} : {etat['description'].lower()})",
)

# Informations complémentaires (si disponibles)
col1, col2 = st.columns(2)
if "en_service" in df.columns:
    col1.write(f"**En service** : {s['en_service']}")
if "retour_possible" in df.columns:
    col1.write(f"**Retour possible** : {s['retour_possible']}")
col2.write(f"**Position** : {s['lat']:.5f}, {s['lon']:.5f}")

# Carte
station = df[df["nom"] == nom].assign(couleur=[etat["couleur"]])

point = pdk.Layer(
    "ScatterplotLayer",
    data=station,
    get_position="[lon, lat]",
    get_fill_color="couleur",
    get_radius=POINT_FICHE["rayon_m"],
    radius_min_pixels=POINT_FICHE["min_px"],
    radius_max_pixels=POINT_FICHE["max_px"],
)

st.pydeck_chart(
    pdk.Deck(
        map_provider="carto",
        map_style=STYLES_CARTE[STYLE_CARTE_FICHE],
        layers=[point],
        initial_view_state=pdk.ViewState(
            latitude=s["lat"], longitude=s["lon"], zoom=VUE_STATION["zoom"]
        ),
    )
)