
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import threading
import api
import donnees
import recherche
from datetime import datetime, timedelta


# Couleurs
fond = "#101827"
sidebar = "#172438"
bleu = "#167D9A"
blanc = "#FFFFFF"
gris = "#AAB7C4"

seismes = []
seismes_affiches = []


# Conversion des donnees USGS
def convertir_donnees(features):
    resultat = []

    for element in features:
        proprietes = element["properties"]

        if element.get("geometry") is None:
            continue

        coordonnees = element["geometry"]["coordinates"]

        temps = proprietes.get("time")

        if temps is not None:
            date = datetime.fromtimestamp(
                temps / 1000
            ).strftime("%Y-%m-%d %H:%M")
        else:
            date = "Inconnue"

        seisme = {
            "lieu": proprietes.get("place", "Inconnu"),
            "magnitude": proprietes.get("mag"),
            "profondeur": coordonnees[2],
            "date": date
        }

        resultat.append(seisme)

    return resultat


# Fenetre principale
fenetre = tk.Tk()
fenetre.title("Global Earthquake Monitor")
fenetre.geometry("1150x720")
fenetre.configure(bg=fond)


# Afficher les seismes
def afficher_liste(liste):
    global seismes_affiches

    seismes_affiches = liste

    for element in tableau.get_children():
        tableau.delete(element)

    for i, s in enumerate(liste):
        tableau.insert(
            "",
            "end",
            iid=str(i),
            values=(
                s.get("lieu", "Inconnu"),
                s.get("magnitude", "N/A"),
                s.get("profondeur", "N/A"),
                s.get("date", "N/A")
            )
        )


# Statistiques
def actualiser_statistiques():
    total = len(seismes)

    magnitudes = []

    for s in seismes:
        try:
            magnitudes.append(float(s["magnitude"]))
        except (TypeError, ValueError, KeyError):
            pass

    maximum = max(magnitudes) if magnitudes else 0

    total_label.config(text=str(total))
    magnitude_label.config(text=str(maximum))

    date_label.config(
        text=datetime.now().strftime("%Y-%m-%d %H:%M")
    )


# Fin du chargement
def terminer_actualisation(resultat, erreur):
    global seismes

    bouton_refresh.config(state="normal")

    if erreur:
        status_label.config(text="Erreur de chargement")

        messagebox.showerror(
            "Erreur",
            erreur
        )
        return

    seismes = resultat

    afficher_liste(seismes)
    actualiser_statistiques()

    status_label.config(
        text="Data loaded successfully"
    )

    messagebox.showinfo(
        "Success",
        str(len(seismes)) + " earthquakes loaded successfully."
    )


# Chargement des donnees en arriere-plan
def charger_en_arriere_plan():
    try:
        date_fin = datetime.now()
        date_debut = date_fin - timedelta(days=30)

        features = api.chercher_seismes(
            date_debut.strftime("%Y-%m-%d"),
            date_fin.strftime("%Y-%m-%d"),
            2
        )

        if features is not None:
            resultat = convertir_donnees(features)
            donnees.sauvegarder_donnees(resultat)
            erreur = None

        else:
            resultat = donnees.charger_donnees()
            erreur = None

            if not resultat:
                erreur = "Impossible de recuperer les donnees USGS."

    except Exception as e:
        resultat = []
        erreur = str(e)

    fenetre.after(
        0,
        lambda: terminer_actualisation(resultat, erreur)
    )


# Actualiser les donnees
def actualiser_donnees():
    bouton_refresh.config(state="disabled")

    status_label.config(
        text="Loading data from USGS..."
    )

    tableau.delete(*tableau.get_children())

    thread = threading.Thread(
        target=charger_en_arriere_plan,
        daemon=True
    )

    thread.start()


# Recherche
def chercher():
    terme = simpledialog.askstring(
        "Search",
        "Enter country or region:"
    )

    if terme is None:
        return

    magnitude = simpledialog.askstring(
        "Search",
        "Minimum magnitude (leave empty to ignore):"
    )

    if magnitude is None:
        return

    try:
        if magnitude.strip():
            mag = float(magnitude)
        else:
            mag = -1

    except ValueError:
        messagebox.showerror(
            "Error",
            "Magnitude invalide."
        )
        return

    resultats = recherche.rechercher_seismes(
        seismes,
        terme=terme,
        mag_min=mag
    )

    afficher_liste(resultats)

    messagebox.showinfo(
        "Search",
        str(len(resultats)) + " earthquakes found."
    )


# Afficher les favoris
def afficher_favoris():
    favoris = donnees.charger_favoris()
    afficher_liste(favoris)


# Ajouter aux favoris
def ajouter_favori():
    selection = tableau.selection()

    if not selection:
        messagebox.showwarning(
            "Attention",
            "Select an earthquake first."
        )
        return

    numero = int(selection[0])
    seisme = seismes_affiches[numero]

    donnees.ajouter_favori(seisme)

    messagebox.showinfo(
        "Favorites",
        "Earthquake added to favorites."
    )


# Comparer deux seismes
def comparer():
    selection = tableau.selection()

    if len(selection) != 2:
        messagebox.showwarning(
            "Attention",
            "Select exactly two earthquakes."
        )
        return

    s1 = seismes_affiches[int(selection[0])]
    s2 = seismes_affiches[int(selection[1])]

    texte = (
        "FIRST EARTHQUAKE\n"
        "Location: " + str(s1["lieu"]) + "\n"
        "Magnitude: " + str(s1["magnitude"]) + "\n\n"
        "SECOND EARTHQUAKE\n"
        "Location: " + str(s2["lieu"]) + "\n"
        "Magnitude: " + str(s2["magnitude"])
    )

    messagebox.showinfo(
        "Comparison",
        texte
    )


# Sidebar
menu = tk.Frame(
    fenetre,
    bg=sidebar,
    width=230
)

menu.pack(
    side="left",
    fill="y"
)

menu.pack_propagate(False)

tk.Label(
    menu,
    text="EARTHQUAKE\nMONITOR",
    font=("Arial", 19, "bold"),
    bg=sidebar,
    fg=blanc
).pack(pady=35)


def bouton_menu(texte, fonction):
    tk.Button(
        menu,
        text=texte,
        font=("Arial", 12),
        bg=sidebar,
        fg=blanc,
        activebackground=bleu,
        activeforeground=blanc,
        relief="flat",
        width=22,
        pady=12,
        command=fonction
    ).pack(pady=5)


# Partie principale
contenu = tk.Frame(
    fenetre,
    bg=fond
)

contenu.pack(
    side="left",
    fill="both",
    expand=True,
    padx=25,
    pady=20
)


tk.Label(
    contenu,
    text="Dashboard",
    font=("Arial", 25, "bold"),
    bg=fond,
    fg=blanc
).pack(anchor="w")


tk.Label(
    contenu,
    text="Global Earthquake Monitoring System",
    font=("Arial", 11),
    bg=fond,
    fg=gris
).pack(anchor="w", pady=5)


# Statistiques
stats = tk.Frame(
    contenu,
    bg=fond
)

stats.pack(
    fill="x",
    pady=25
)


def carte(parent, titre, valeur):
    cadre = tk.Frame(
        parent,
        bg=sidebar,
        padx=15,
        pady=15
    )

    cadre.pack(
        side="left",
        expand=True,
        fill="x",
        padx=8
    )

    tk.Label(
        cadre,
        text=titre,
        font=("Arial", 10),
        bg=sidebar,
        fg=gris
    ).pack(anchor="w")

    label = tk.Label(
        cadre,
        text=valeur,
        font=("Arial", 20, "bold"),
        bg=sidebar,
        fg=blanc
    )

    label.pack(
        anchor="w",
        pady=10
    )

    return label


total_label = carte(
    stats,
    "Total Earthquakes",
    "0"
)

magnitude_label = carte(
    stats,
    "Highest Magnitude",
    "0.0"
)

date_label = carte(
    stats,
    "Last Update",
    "--"
)


# Boutons d'action
actions = tk.Frame(
    contenu,
    bg=fond
)

actions.pack(
    fill="x",
    pady=10
)


bouton_refresh = tk.Button(
    actions,
    text="Refresh Data",
    bg=bleu,
    fg=blanc,
    command=actualiser_donnees,
    padx=12,
    pady=8
)

bouton_refresh.pack(
    side="left",
    padx=5
)


tk.Button(
    actions,
    text="Add Favorite",
    bg=sidebar,
    fg=blanc,
    command=ajouter_favori,
    padx=12,
    pady=8
).pack(side="left", padx=5)


tk.Button(
    actions,
    text="Compare",
    bg=sidebar,
    fg=blanc,
    command=comparer,
    padx=12,
    pady=8
).pack(side="left", padx=5)


# Statut
status_label = tk.Label(
    contenu,
    text="Ready",
    font=("Arial", 10),
    bg=fond,
    fg=gris
)

status_label.pack(
    anchor="w",
    pady=5
)


# Tableau
tk.Label(
    contenu,
    text="Recent Earthquakes",
    font=("Arial", 17, "bold"),
    bg=fond,
    fg=blanc
).pack(
    anchor="w",
    pady=10
)


colonnes = (
    "lieu",
    "magnitude",
    "profondeur",
    "date"
)


tableau = ttk.Treeview(
    contenu,
    columns=colonnes,
    show="headings",
    height=12,
    selectmode="extended"
)


tableau.heading("lieu", text="Location")
tableau.heading("magnitude", text="Magnitude")
tableau.heading("profondeur", text="Depth (km)")
tableau.heading("date", text="Date")


tableau.column("lieu", width=350)
tableau.column("magnitude", width=110)
tableau.column("profondeur", width=120)
tableau.column("date", width=170)


tableau.pack(
    fill="both",
    expand=True
)


# Style du tableau
style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="#203047",
    foreground="white",
    fieldbackground="#203047",
    rowheight=30
)

style.configure(
    "Treeview.Heading",
    background=bleu,
    foreground="white",
    font=("Arial", 10, "bold")
)


# Menu fonctionnel
bouton_menu(
    "Dashboard",
    lambda: afficher_liste(seismes)
)

bouton_menu(
    "Search Earthquakes",
    chercher
)

bouton_menu(
    "Explore by Region",
    chercher
)

bouton_menu(
    "Compare Earthquakes",
    comparer
)

bouton_menu(
    "Favorites",
    afficher_favoris
)


# Chargement initial des anciennes donnees
seismes = donnees.charger_donnees()

afficher_liste(seismes)
actualiser_statistiques()


# Lancement
fenetre.mainloop()
