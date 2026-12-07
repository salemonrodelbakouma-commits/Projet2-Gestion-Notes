# PROJET 2 : Gestion des Notes des Etudiants

etudiants = []

def ajouter_etudiant():
    nom = input("Nom de l'etudiant : ")
    note1 = float(input("Note 1 : "))
    note2 = float(input("Note 2 : "))
    note3 = float(input("Note 3 : "))
    moyenne = (note1 + note2 + note3) / 3

    if moyenne >= 16:
        mention = "Excellent"
    elif moyenne >= 14:
        mention = "Tres bien"
    elif moyenne >= 12:
        mention = "Bien"
    elif moyenne >= 10:
        mention = "Passable"
    else:
        mention = "Echec"

    etudiants.append([nom, note1, note2, note3, moyenne, mention])
    print("Etudiant ajoute avec succes !")

def afficher_etudiants():
    if len(etudiants) == 0:
        print("Aucun etudiant enregistre.")
    else:
        for e in etudiants:
            print(f"{e[0]} - Notes: {e[1]}, {e[2]}, {e[3]} - Moyenne: {e[4]:.2f} - Mention: {e[5]}")

# Programme principal
while True:
    print("\n--- MENU ---")
    print("1. Ajouter un etudiant")
    print("2. Afficher les etudiants")
    print("3. Quitter")
    choix = input("Choix : ")

    if choix == "1":
        ajouter_etudiant()
    elif choix == "2":
        afficher_etudiants()
    elif choix == "3":
        print("Au revoir !")
        break
    else:
        print("Choix invalide !")
