class Voiture:
    def __init__(self, matricule, marque, couleur):
        self.matricule = matricule
        self.marque = marque
        self.couleur = couleur

    def afficherinformations(self):
        print("Matricule :", self.matricule)
        print("Marque :", self.marque)
        print("Couleur :", self.couleur)

class Parc:
    def __init__(self, id, adresse, capacite):
        self.id = id
        self.adresse = adresse
        self.capacite = capacite
        self.liste_voitures = []

    def entrer_voiture(self, voiture):
        if voiture in self.liste_voitures:
            print("La voiture est déjà dans le parc")
        elif self.capacite == 0:
            print("La capacité maximale du parc est atteinte")
        else:
            self.liste_voitures.append(voiture)
            self.capacite -= 1
            print("Voiture ajoutée au parc")

    def sortir_voiture(self, voiture):
        if voiture not in self.liste_voitures:
            print("La voiture n'est pas dans le parc")
        else:
            self.liste_voitures.remove(voiture)
            self.capacite += 1
            print("La voiture est sortie du parc")

    def nbr_places_libres(self):
        return self.capacite

p1 = Parc(1, "Toronto", 3)

v1 = Voiture("DZ15", "Mercedes", "Blanche")
v2 = Voiture("DZ31", "BMW", "Noir")
v3 = Voiture("DZ16", "Toyota", "Noir")
v4 = Voiture("DZ35", "Audi", "Blanche")

p1.entrer_voiture(v1)
v1.afficher_informations()

p1.entrer_voiture(v2)
v2.afficher_informations()

p1.entrer_voiture(v3)
v3.afficher_informations()

p1.entrer_voiture(v4)

p1.sortir_voiture(v1)
p1.sortir_voiture(v2)
p1.sortir_voiture(v4)

print("Nombre de places libres :", p1.nbr_places_libres())