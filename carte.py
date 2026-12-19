import random
from erreurs import PileVideError, FileVideError
from pilefile import Pile, File

#------------------------------------------------------------------------
#Matis
class Carte:
    def __init__(self, couleur, valeur, sens=False): #False pour cacher
        self.couleur = couleur
        self.noir = couleur in [1,4] #regarde directement si c'est un pique ou un trefle
        self.rouge = not self.noir #si c'est pas un noir alors c'est un rouge
        self.valeur = valeur
        self.__sens = sens
        
    def get_sens(self):
        return self.__sens
        
    def set_sens(self, sens=False):
        self.__sens = sens
    
class Paquet:
    def __init__(self):
        self.cree_paquet()
        self.melanger_paquet()
        
    def cree_paquet(self):
        self.pile = Pile()
        for col in range(1,5): #cree les 4 symboles (pique, coeur, carreau et trefle)
            for val in range(1,14): #cree chaque numeros de 1 à 10 + les 3 figure
                self.pile.empiler(Carte(col,val))
    
    def melanger_paquet(self):
        temp = [] #Liste temporaire pour dump tout le contenu du paquet qui est ranger pour le mettre dans le shuffle
        while not self.pile.est_vide(): #comme pour les files on va vider donc on regarde tant que cest pas vide on fait
            temp.append(self.pile.depiler()) #on remplis la liste temp de la pile (paquet ranger)
        random.shuffle(temp) #on va shuffle donc mettre aleatoirement les cartes
        for _ in range(len(temp)):
                self.pile.empiler(temp.pop()) #et la on va remettre les carte cette fois dans le desordre de nouveaux dans le paquet
    
    def tirer(self)-> Carte:
        return self.pile.depiler() #ca va pop la carte du dessus et renvoyer
    
    def est_vide(self)-> bool:
        return self.pile.est_vide() #renvoie un boolean pour voir si cest vide

class Colonne:
    def __init__(self):
        self.cachee = Pile() #Creation de pile et file pour la partie cachee (pile cdc) et visible (file cdc)
        self.visible = File()
    
    def ajouter_carte_cachee(self, carte:Carte):
        self.cachee.empiler(carte) #on a en entree un carte qu'on va ajouter et on va l'empiler (elle est cacher on a pas encore toucher a son sens)
        
    def retourner_carte(self):
        if self.cachee.est_vide():
            raise PileVideError()
        temp:Carte = self.cachee.depiler() #Avec une variable temporaire on va depiler la carte (:Carte) et on va la stocker car cest un pop
        temp.set_sens(True) #on retourne la carte donc on modifie son sens avec le accesseur 
        self.visible.enfiler(temp) #puis comme on a changer son sens il est dans la file des visible!

    def retourner_si_besoin(self) -> bool:
        if self.visible.est_vide() and not self.cachee.est_vide():
            self.retourner_carte()
            return True
        return False

    def derniere_visible(self):
        if self.visible.est_vide():
            return None
        return self.visible.sommet()
    
    def retirer_derniere(self) -> Carte:
        if self.visible.est_vide():
            raise FileVideError()
        n = self.visible.taille()
        tmp = File()
        for _ in range(n - 1):
            tmp.enfiler(self.visible.defiler())
        res = self.visible.defiler()
        while not tmp.est_vide():
            self.visible.enfiler(tmp.defiler())
        return res
    
    def est_vide(self):
        return self.visible.est_vide() and self.cachee.est_vide()
            
    def ajouter_carte_visible(self,carte):
        self.visible.enfiler(carte)

    def prendre_carte(self, ncartes: int = 1) -> File:
        if ncartes < 0 or ncartes > self.visible.taille():
            raise ValueError("ncartes hors bornes")
        n = self.visible.taille()
        tmp = File()
        for _ in range(n - ncartes):
            tmp.enfiler(self.visible.defiler())
        res = File()
        for _ in range(ncartes):
            res.enfiler(self.visible.defiler())
        while not tmp.est_vide():
            self.visible.enfiler(tmp.defiler())
        return res

class Visible:
    # classe pour fondation&talon
    def __init__(self):
        self.file = File()

    def tirer(self)-> Carte:
        return self.file.defiler()
    
    def est_vide(self)-> bool:
        return self.file.est_vide() 
    
    def prendre_carte(self) -> Carte:
        # identique à celui du colonne mais pour juste une carte
        tmp = [self.file.defiler() for _ in range(self.file.taille()-1)] 
        res = self.file.defiler()
        for i in range(self.file.taille()-1):
            self.file.enfiler(tmp.pop(0))
        return res

    def placer_sur_pioche(self) -> Carte:
        # ce methode est pour le talon
        tmp:Carte = self.file.defiler()
        tmp.set_sens(False)
        return tmp

    def retourner_carte(self):
        tmp = self.prendre_carte()
        sens = tmp.get_sens()
        tmp.set_sens(not(sens))
        self.placer_carte(tmp)
        
    def placer_carte(self,carte):
        tmp = File() # création d'un variable temporaire
        while not self.est_vide():
            tmp.enfiler(self.file.defiler())
        self.file.enfiler(carte) #on place la carte au tête du talon/fondation, celui qu'on va pouvoir interagir avec
        while not tmp.est_vide():
            self.file.enfiler(tmp.defiler()) #on enfile le file après cette carte
    #Matis
    def derniere_carte(self):
        return self.file.sommet()
    
    def taille(self):
        return self.file.taille()