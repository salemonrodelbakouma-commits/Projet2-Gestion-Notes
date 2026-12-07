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
