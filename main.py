import api
import recherche
import donnees
from datetime import datetime, timedelta


def convertir_donnees(features):

    seismes = []

    for element in features:

        proprietes = element["properties"]
        coordonnees = element["geometry"]["coordinates"]

        date = datetime.fromtimestamp(
            proprietes["time"] / 1000
        ).strftime("%Y-%m-%d %H:%M")

        seisme = {
            "lieu": proprietes.get("place", "Inconnu"),
            "magnitude": proprietes.get("mag"),
            "profondeur": coordonnees[2],
            "date": date
        }

        seismes.append(seisme)

    return seismes


def afficher_menu():

    print("\n===== GLOBAL EARTHQUAKE MONITOR =====")
    print("1. Search for earthquakes")
    print("2. Explore earthquakes by region")
    print("3. Compare two earthquakes")
    print("4. Add an earthquake to favorites")
    print("5. Display favorites")
    print("6. Exit")


def afficher_resultats(resultats):

    if not resultats:
        print("Aucun resultat trouve.")
        return

    for i, seisme in enumerate(resultats, 1):
        print("-------------------------")
        print("Numero :", i)
        print("Lieu :", seisme["lieu"])
        print("Magnitude :", seisme["magnitude"])
        print("Profondeur :", seisme["profondeur"], "km")
        print("Date :", seisme["date"])

    print("-------------------------")
    print("Nombre de seismes :", len(resultats))


def main():

    print("Chargement des donnees...")

    date_fin = datetime.now()
    date_debut = date_fin - timedelta(days=30)

    features = api.chercher_seismes(
        date_debut.strftime("%Y-%m-%d"),
        date_fin.strftime("%Y-%m-%d"),
        2
    )

    if features is not None:
        seismes = convertir_donnees(features)
        donnees.sauvegarder_donnees(seismes)
    else:
        print("Utilisation des anciennes donnees.")
        seismes = donnees.charger_donnees()

    while True:

        afficher_menu()

        choix = input("Enter your choice: ").strip()

        if choix == "1":

            resultats = recherche.rechercher_seismes(seismes)
            afficher_resultats(resultats)

        elif choix == "2":

            pays = input("Enter country or region: ").strip()

            resultats = recherche.rechercher_seismes(
                seismes, terme=pays
            )

            afficher_resultats(resultats)

        elif choix == "3":

            if len(seismes) < 2:
                print("Pas assez de seismes pour comparer.")
                continue

            afficher_resultats(seismes)

            try:
                n1 = int(input("Choose first earthquake number: "))
                n2 = int(input("Choose second earthquake number: "))

                if n1 < 1 or n1 > len(seismes):
                    print("Numero invalide.")
                    continue

                if n2 < 1 or n2 > len(seismes):
                    print("Numero invalide.")
                    continue

                s1 = seismes[n1 - 1]
                s2 = seismes[n2 - 1]

                print("\n===== COMPARISON =====")
                print("First earthquake:", s1["lieu"])
                print("Magnitude:", s1["magnitude"])

                print("Second earthquake:", s2["lieu"])
                print("Magnitude:", s2["magnitude"])

            except ValueError:
                print("Veuillez entrer des nombres.")

        elif choix == "4":

            afficher_resultats(seismes)

            try:
                numero = int(input("Choose earthquake number: "))

                if 1 <= numero <= len(seismes):
                    donnees.ajouter_favori(seismes[numero - 1])
                else:
                    print("Numero invalide.")

            except ValueError:
                print("Veuillez entrer un nombre.")

        elif choix == "5":

            donnees.afficher_favoris()

        elif choix == "6":

            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()