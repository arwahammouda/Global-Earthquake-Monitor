import json

FICHIER = "seismes.json"
FICHIER_FAVORIS = "favoris.json"


def charger_donnees():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Erreur : fichier JSON invalide.")
        return []


def sauvegarder_donnees(seismes):
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(seismes, f, ensure_ascii=False, indent=4)

        print("Donnees enregistrees.")

    except OSError as e:
        print("Erreur d'enregistrement :", e)


def ajouter_seisme(seisme):
    seismes = charger_donnees()
    seismes.append(seisme)
    sauvegarder_donnees(seismes)


def charger_favoris():
    try:
        with open(FICHIER_FAVORIS, "r", encoding="utf-8") as f:
            return json.load(f)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Erreur : fichier favoris invalide.")
        return []


def ajouter_favori(seisme):
    favoris = charger_favoris()
    favoris.append(seisme)

    try:
        with open(FICHIER_FAVORIS, "w", encoding="utf-8") as f:
            json.dump(favoris, f, ensure_ascii=False, indent=4)

        print("Ajoute aux favoris.")

    except OSError as e:
        print("Erreur :", e)


def afficher_favoris():
    favoris = charger_favoris()

    if not favoris:
        print("Aucun favori enregistre.")
        return

    for seisme in favoris:
        print("-------------------------")
        print("Lieu :", seisme.get("lieu"))
        print("Magnitude :", seisme.get("magnitude"))
        print("Date :", seisme.get("date"))
        print("Profondeur :", seisme.get("profondeur"), "km")