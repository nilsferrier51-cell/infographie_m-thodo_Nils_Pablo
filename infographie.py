import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pywaffle import Waffle
import plotly.graph_objects as go

# config page
st.set_page_config(page_title="Infographie Pablo et Nils", layout="centered")
st.title("L'accès à l'eau potable dans le monde")
st.write("Comparez la population en fonction de l'eau potable disponible chaque année.")

# selection pays
data = {
    'Pays': ['France', 'USA', 'Canada', 'Egypt', 'India'],
    'Population': [7, 35, 4, 12, 147],
    'Eau Potable': [2, 33, 32, 1, 21]
    }
df = pd.DataFrame(data)

pays_choisi = st.selectbox("Sélectionnez un pays pour observer le contraste :", df['Pays'])

donnees_pays = df[df['Pays'] == pays_choisi].iloc[0]
pop_val = int(donnees_pays['Population'])
eau_val = int(donnees_pays['Eau Potable'])

st.subheader(f"Statistiques visuelles pour : {pays_choisi}")

# graphique pictogrammes
st.markdown("### Habitants")
st.write("🧍‍♂️ " * pop_val)

st.markdown("### Eau Potable disponible")
st.write("💧 " * eau_val)

st.write("Echelle : 1 personnage = 10 million d'habitants, 1 goutte = Une centaine de milliard de m^3") 

# carte
st.subheader(f"Carte des flux d'approvisionnement en eau pour : {pays_choisi}")
st.write("L'épaisseur des lignes représente le volume de l'échange.")

# tous les flux
tous_les_flux = [
    # vers USA
    {"depart": "Italie", "arrivee": "USA", "lon": [12.49, -77.03], "lat": [41.90, 38.89], "epaisseur": 3.5, "couleur": "dodgerblue"},
    {"depart": "Fidji", "arrivee": "USA", "lon": [178.44, -77.03], "lat": [-18.14, 38.89], "epaisseur": 2.2, "couleur": "red"},
    {"depart": "France", "arrivee": "USA", "lon": [2.35, -77.03], "lat": [48.85, 38.89], "epaisseur": 1.7, "couleur": "limegreen"},
    {"depart": "Mexique", "arrivee": "USA", "lon": [-99.13, -77.03], "lat": [19.43, 38.89], "epaisseur": 1.3, "couleur": "violet"},
    
    # vers France
    {"depart": "Italie", "arrivee": "France", "lon": [12.49, 2.35], "lat": [41.90, 48.85], "epaisseur": 7.5, "couleur": "red"},
    {"depart": "Belgique", "arrivee": "France", "lon": [4.35, 2.35], "lat": [50.85, 48.85], "epaisseur": 0.9, "couleur": "dodgerblue"},
    {"depart": "Luxembourg", "arrivee": "France", "lon": [6.13, 2.35], "lat": [49.61, 48.85], "epaisseur": 0.5, "couleur": "violet"},
    {"depart": "Espagne", "arrivee": "France", "lon": [-3.70, 2.35], "lat": [40.41, 48.85], "epaisseur": 0.3, "couleur": "orange"},
    
    # vers India
    {"depart": "France", "arrivee": "India", "lon": [2.35, 77.20], "lat": [48.85, 28.61], "epaisseur": 4.5, "couleur": "indigo"},
    {"depart": "Bouthan", "arrivee": "India", "lon": [89.63, 77.20], "lat": [27.47, 28.61], "epaisseur": 2.9, "couleur": "red"},
    {"depart": "Belgique", "arrivee": "India", "lon": [4.35, 77.20], "lat": [50.85, 28.61], "epaisseur": 1.5, "couleur": "violet"},
    {"depart": "Royaume Uni", "arrivee": "India", "lon": [-0.12, 77.20], "lat": [51.50, 28.61], "epaisseur": 0.3, "couleur": "orange"},
    
    # vers Canada
    {"depart": "USA", "arrivee": "Canada", "lon": [-77.03, -75.69], "lat": [38.89, 45.42], "epaisseur": 3.6, "couleur": "orange"},
    {"depart": "France", "arrivee": "Canada", "lon": [2.35, -75.69], "lat": [48.85, 45.42], "epaisseur": 3, "couleur": "coral"},
    {"depart": "Italie", "arrivee": "Canada", "lon": [12.49, -75.69], "lat": [41.90, 45.42], "epaisseur": 2.4, "couleur": "indigo"},
    {"depart": "Fidji", "arrivee": "Canada", "lon": [178.44, -75.69], "lat": [-18.14, 45.42], "epaisseur": 0.3, "couleur": "red"},
    
    # vers Egypt
    {"depart": "Italie", "arrivee": "Egypt", "lon": [12.49, 31.23], "lat": [41.90, 30.04], "epaisseur": 7, "couleur": "dodgerblue"},
    {"depart": "France", "arrivee": "Egypt", "lon": [2.35, 31.23], "lat": [48.85, 30.04], "epaisseur": 1.4, "couleur": "hotpink"},
    {"depart": "Pays-bas", "arrivee": "Egypt", "lon": [4.90, 31.23], "lat": [52.36, 30.04], "epaisseur": 0.6, "couleur": "red"},
    {"depart": "Royaume Uni", "arrivee": "Egypt", "lon": [-0.12, 31.23], "lat": [51.50, 30.04], "epaisseur": 0.35, "couleur": "dodgerblue"},
    {"depart": "Turquie", "arrivee": "Egypt", "lon": [32.85, 31.23], "lat": [39.93, 30.04], "epaisseur": 0.2, "couleur": "limegreen"}
]

# flux du pays choisi
flux_a_afficher = []
for flux in tous_les_flux:
    # pays à montrer
    if flux["depart"] == pays_choisi or flux["arrivee"] == pays_choisi:
        flux_a_afficher.append(flux)

# iitialisation de la carte
fig = go.Figure()

if len(flux_a_afficher) > 0:
    for flux in flux_a_afficher:
        fig.add_trace(go.Scattergeo(
            lon = flux["lon"],
            lat = flux["lat"],
            mode = 'lines',
            line = dict(width = flux["epaisseur"], color = flux["couleur"]),
            name = f"{flux['depart']} -> {flux['arrivee']}"
        ))
else: print('rien')
   
# design carte
fig.update_layout(
    geo = dict(
        showland = True,
        landcolor = "rgb(243, 243, 243)",
        countrycolor = "rgb(204, 204, 204)",
        showocean = True,
        oceancolor = "rgba(173, 216, 230, 0.4)",
        projection_type = "natural earth"
    ),
    margin=dict(l=0, r=0, t=10, b=0)
)

#  afficher carte
st.plotly_chart(fig, use_container_width=True)