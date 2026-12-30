import api
import recherche
import donnees


def afficher_menu():
    print("\n===== SMART COUNTRY EXPLORER =====")
    print("1. Search for a country")
    print("2. Explore by continent")
    print("3. Compare two countries")
    print("4. Add to favorites")
    print("5. Display favorites")
    print("6. Exit")


def main():
    while True:
        afficher_menu()

        choix = input("Enter your choice: ")

        if choix == "1":
            pass

        elif choix == "2":
            pass

        elif choix == "3":
            pass

        elif choix == "4":
            pass

        elif choix == "5":
            pass

        elif choix == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()