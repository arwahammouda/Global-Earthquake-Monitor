def rechercher_pays(pays_liste, terme=None):
    """Recherche tous les pays dont le nom, la capitale ou la région correspond."""
    if not isinstance(pays_liste, list):
        print("Erreur : la collection de pays est invalide.")
        return []

    if terme is None:
        terme = input("Entrez un nom de pays, capitale ou région : ").strip()
    else:
        terme = str(terme).strip()

    if not terme:
        print("Recherche invalide (champ vide).")
        return []

    terme_min = terme.lower()
    resultats = [
        pays
        for pays in pays_liste
        if isinstance(pays, dict)
        and (
            terme_min in str(pays.get("nom", "")).lower()
            or terme_min in str(pays.get("capitale", "")).lower()
            or terme_min in str(pays.get("region", "")).lower()
        )
    ]

    if not resultats:
        print("Aucun pays trouvé.")
        return []

    print(f"\n{len(resultats)} résultat(s) trouvé(s) :")
    for pays in resultats:
        print(f"- Pays : {pays.get('nom', 'Inconnu')}")
        print(f" Capitale : {pays.get('capitale', 'N/A')}")
        print(f" Région : {pays.get('region', 'N/A')}")
        print(f" Population: {pays.get('population', 'N/A')}")

    return resultats


if __name__ == "__main__":
    donnees_test = [
        {
            "nom": "Tunisie",
            "capitale": "Tunis",
            "region": "Africa",
            "population": 12400000,
        },
        {
            "nom": "France",
            "capitale": "Paris",
            "region": "Europe",
            "population": 68000000,
        },
        {"nom": "Canada", "capitale": "Ottawa"},
    ]
    rechercher_pays(donnees_test)
