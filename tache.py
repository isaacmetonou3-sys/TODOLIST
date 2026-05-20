import json

class Tache :
    def __init__(self, fichier = "Taches.json"):
        self.fichier = fichier 
        self.Tache = self.lire()

    def lire(self):
        with open(self.fichier, "r") as f:
            return json.load(f)

    def ecrire(self):
        with open(self.fichier, "w") as f:
            json.dump(self.Tache, f, indent = 4)

    def ajouter_tache(self):
        titre = input("Entrez la tache à ajouter:")
        self.Tache.append(titre)
        self.ecrire()
        print("Tache ajoutée")

    def afficher_les_taches(self):
        if not self.Tache:
            print("aucune tache")
        else:
            print("LISTE DES TACHES")
            for i, t in enumerate(self.Tache):
                print(f"{i+1} - {t}")

    def supprimer_tache(self):
        self.afficher_les_taches()
        suppression = int(input("Numéro de la tache à supprimer:"))
        if suppression > len(self.Tache):
            print("entrez un numero valide")

        else:
            self.Tache.pop(suppression -1)
            self.ecrire()


    def menu(self):
        while True:
            print("""BIENVENUE SUR LE GESTIONNAIRE DE TACHE
                  1-ajouter une tache
                  2-suprrimer une tache
                  3-afficher les taches
                  4-Quitter""")
            
            choix = input("choix:")
            if choix =="1":
                self.ajouter_tache()
            elif choix =="2":
                self.supprimer_tache()
            elif choix =="3":
                self.afficher_les_taches()
            elif choix =="4":
                print("au revoir")
                break
            else:
                print("choix invalide")

tachess = Tache()
tachess.menu()