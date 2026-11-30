class Module:
    def __init__(self, titre, nombres_heures):
        self.titre = titre
        self.nombres_heures = nombres_heures
        
class Apprenant:
    def __init__(self, nom, identifiant):
        self.nom = nom
        self.identifiant = identifiant
        self.modules = []
        
    def inscrire(self, module):
        if module not in self.modules:
            self.modules.append(module)
        
    def afficher_modules(self):
        print(f"Apprenant: {self.nom} (ID: {self.identifiant})")
        if not self.modules:
            print("Aucun module.")
        for m in self.modules:
            print(f" -{m.titre} ({m.nombres_heures}h)")  
            
python = Module("Python", 50)
bd = Module("Base de donnes", 37)
web = Module("Developpement web", 42) 

c1 = Apprenant("Koto","C002")
c2 = Apprenant("Nomena","C007") 

c1.inscrire(python)
c1.inscrire(bd)

c2.inscrire(python)
c2.inscrire(web)

c1.afficher_modules()
print()
c2.afficher_modules()



         
            
            
                              