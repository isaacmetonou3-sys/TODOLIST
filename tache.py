import json

class Tache :
    def __init__(self, fichier = "Taches.json"):
        self.fichier = fichier 
        self.Tache = self.lire()