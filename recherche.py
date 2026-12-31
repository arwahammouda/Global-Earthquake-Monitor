def rechercher_seismes(seismes_liste, terme=None, mag_min=None):

    if not isinstance(seismes_liste, list):
        print("Erreur : liste invalide.")
        return []

    if terme is None:
        terme = input("Entrez un pays ou une region : ").strip()

    if mag_min is None:
        mag_input = input("Magnitude minimale (vide pour ignorer) : ").strip()

        if mag_input:
            try:
                mag_min = float(mag_input)
            except ValueError:
                print("Magnitude invalide.")
                mag_min = None

    resultats = []

    for seisme in seismes_liste:

        lieu = str(seisme.get("lieu", ""))

        if terme and terme.lower() not in lieu.lower():
            continue

        if mag_min is not None:
            try:
                magnitude = float(seisme.get("magnitude"))
            except (TypeError, ValueError):
                continue

            if magnitude < mag_min:
                continue

        resultats.append(seisme)

    return resultats