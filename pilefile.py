#10/11/26
#Matis Zhang

from erreurs import FileVideError, PileVideError


class Pile:
    def __init__(self):
        self.creer_pile_vide()
        
    def creer_pile_vide(self):
        self.p = []
        
    def est_vide(self):
        return self.p == []
    
    def taille(self):
        return len(self.p)
    
    def sommet(self):
        if self.est_vide():
            raise PileVideError()
        else:
            return self.p[-1]
    
    def empiler(self, val):
        self.p.append(val)
        
    def depiler(self):
        if self.est_vide():
            raise PileVideError()
        else:
            return self.p.pop()

class File:
    def __init__(self):
        self.entree = Pile()
        self.sortie = Pile()
    
    def est_vide(self):
        return self.entree.est_vide() and self.sortie.est_vide() 
    
    def sommet(self):
        if self.est_vide():
            raise FileVideError()
        else:
            if self.sortie.est_vide():
                while not self.entree.est_vide(): 
                    self.sortie.empiler(self.entree.depiler())
            return self.sortie.sommet()
    
    def enfiler(self, val):
        self.entree.empiler(val)
    
    def defiler(self):
        if self.est_vide():
            raise FileVideError()
        else:
            if self.sortie.est_vide():
                while not self.entree.est_vide(): 
                    self.sortie.empiler(self.entree.depiler())
            return self.sortie.depiler()
        
    def taille(self):
        return self.entree.taille() + self.sortie.taille()