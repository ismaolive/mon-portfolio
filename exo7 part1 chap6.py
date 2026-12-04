class Transport:
    
    def se_deplacer(self):
        print("Le transport se deplace.")
    
class Voiture(Transport):
    
    def se_deplacer(self):
        print("La voiture se deplace sur la route")
    
class Avion(Transport):
    def se_deplacer(self):
        print("L'avion vole dans les aires")
        
class Bateau(Transport):
    def se_deplacer(self):
        print("Le bateau navigue sur l'eau") 
        
transports =  [Voiture(), Avion(), Bateau()]

for transport in transports:
    transport.se_deplacer()                       