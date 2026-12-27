def rechercher_seismes(seismes_liste, terme=None, mag_min=None):
    """Recherche les séismes par lieu (pays/région) et/ou par magnitude minimale."""
    if not isinstance(seismes_liste, list):
        print("Erreur : la collection de séismes est invalide.")
        return []

    if terme is None:
        terme = input("Entrez un lieu (pays, région ou ville) : ").strip()
    else:
        terme = str(terme).strip()

    if mag_min is None:
        mag_input = input("Magnitude minimale (laisser vide pour ignorer) : ").strip()
        if mag_input:
            try:
                mag_min = float(mag_input)
            except ValueError:
                print("Magnitude invalide, filtre ignoré.")
                mag_min = None

    if not terme and mag_min is None:
        print("Recherche invalide (tous les champs sont vides).")
        return []

    terme_min = terme.lower()
    resultats = []

    for seisme in seismes_liste:
        if not isinstance(seisme, dict):
            continue

        lieu = str(seisme.get("lieu", ""))
        if terme_min and terme_min not in lieu.lower():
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