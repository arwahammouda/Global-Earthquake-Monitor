import requests
def chercher_seismes(date_debut, date_fin, magnitude_min=2):
    url = "https://earthquake.usgs.gov/fdsnws/event/1/query"
    params = {
        "format": "geojson",
        "starttime": date_debut,
        "endtime": date_fin,
        "minmagnitude": magnitude_min
    }
    try:
        reponse = requests.get(url, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("Pas de connexion au reseau.")
        return None
    if reponse.status_code != 200:
        print("Erreur serveur.")
        return None
    data = reponse.json()
    if "features" not in data:
        print("Aucun resultat.")
        return None
    return data["features"]
if __name__ == "__main__":
    seismes = chercher_seismes("2026-12-01", "2026-12-27", 2)
    if seismes is not None:
        print("Nombre de seismes :", len(seismes))
        for s in seismes[:5]:
            print(s["properties"]["place"])
            print("Magnitude :", s["properties"]["mag"])
