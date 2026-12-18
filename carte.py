import random
from erreurs import PileVideError, FileVideError
from pilefile import Pile, File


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
        temp:Carte = self.cachee.depiler() #Avec une variable temporaire on va depiler la carte (:Carte) et on va la stocker car cest un pop
        temp.set_sens(True) #on retourne la carte donc on modifie son sens avec le accesseur 
        self.visible.enfiler(temp) #puis comme on a changer son sens il est dans la file des visible!
    
    def derniere_visible(self):
        temp = File()
        derniere = None
        while not self.visible.est_vide():
            derniere = self.visible.defiler()
            temp.enfiler(derniere)
        while not temp.est_vide():
            self.visible.enfiler(temp.defiler())
        return derniere
            

class Visible:
    # classe pour fondation&talon
    def __init__(self):
        self.file = File()

    def tirer(self)-> Carte:
        return self.file.defiler()
    
    def est_vide(self)-> bool:
        return self.file.est_vide() 

    def placer_carte(self,carte):
        tmp = File() # création d'un variable temporaire
        while not self.est_vide():
            tmp.enfiler(self.file.defiler())
        self.file.enfiler(carte) #on place la carte au tête du talon/fondation, celui qu'on va pouvoir interagir avec
        while not tmp.est_vide():
            self.file.enfiler(tmp.defiler()) #on enfile le file après cette carte