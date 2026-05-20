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