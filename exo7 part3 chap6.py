class Employe:
    def __init__(self, nom, salaire):
        self.nom = nom
        self.salaire = salaire
        
    def calculer_salaire(self):
        return self.salaire
    
class Developpeur(Employe):
    def __init__(self, nom, salaire, prime_technique):
        super().__init__(nom, salaire)
        self.prime_technique = prime_technique 
        
    def calculer_salaire(self):
        return self.salaire + self.prime_technique
    
class Commercial(Employe):
    def __init__(self, nom, salaire, commission):
        super().__init__(nom, salaire)
        self.commission = commission
        
    def calculer_salaire(self):
        return self.salaire + self.commission 
        
dev1 = Developpeur("Hendry", 250000, 200000)
dev2 =  Developpeur("Fabrice", 400000, 350000)
comm1 = Commercial("Tommy", 300000, 430000)
comm2 = Commercial("Joseph", 900000, 550000)

employes = [dev1, dev2, comm1, comm2]

for employe in employes:
    print("employe", employe.nom)
    print(f"salaire: {employe.calculer_salaire()} Ar")
    print()
    

 
       
        
                 
        