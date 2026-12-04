from math import pi

class Forme:
    nom = "Forme"
    def calculer_surface(self):
            pass
            
class Rectangle(Forme):
    nom = "Rectangle"
    
    def __init__(self, longueur, largeur):
        self.longueur = longueur
        self.largeur = largeur 
        
    def calculer_surface(self):
        return self.longueur*self.largeur
    
class Carre(Forme):
    nom = "Carre"
    
    def __init__(self, cote):
        self.cote = cote
        
    def calculer_surface(self):
        return self.cote**2
    
class Cercle(Forme):
    nom = "Cercle"
    
    def __init__(self, rayon):
        self.rayon = rayon
        
    def calculer_surface(self):
        return pi*self.rayon**2
    
formes = [Rectangle(6, 5), Carre(3), Cercle(3),]
for forme in formes:
    print(f"{forme.nom} : surface = {round(forme.calculer_surface(),2)}") 
           
                       
    