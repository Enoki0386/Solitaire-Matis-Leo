import random
from erreurs import PileVideError, FileVideError
from pilefile import Pile, File
from carte import Carte , Paquet,Colonne , Visible


#initialisation du jeu (on transformera tou ça en choses non globales)


class Plateau:
    def __init__(self):
        self.pioche = Paquet()
        self.talon = Visible()
        self.colonnes = [Colonne() for i in range(7)] 
        self.fondations = [Visible() for i in range(4)] 
        self.actions = Pile()

    def sauvegarder_action(self ,encoded):
        #on empile un action avec son code de type "X-X_(cartes"
        pass

    def tirer_du_pioche(self):
        self.talon.visible.enfiler(self.pioche.tirer())
        self.talon.retourner_carte()
        self.sauvegarder_action()

    def talon_a_pioche(self):
        if self.pioche.est_vide():
            for i in range(self.talon.file.taille()):
                self.pioche.pile.empiler(self.talon.placer_sur_pioche())

    def talon_a_colonne(self,ncolonne):
        self.colonnes[ncolonne].visible.enfiler(self.talon.tirer())

    def colonne_a_colonne(self,nc1 , nc2,ncplaces):
        #on enfile ncplaces cartes du file visible du colonne nc1 à nc2
        tmp = self.colonnes[nc1].prendre_carte(ncplaces)
        for i in range(ncplaces):
            self.colonnes[nc2].placer_carte(tmp.defiler())

    def fondation_a_colonne(self,nfondation,ncolonne):
        self.colonnes[ncolonne].placer_carte(self.fondations[nfondation].tirer())

    def colonne_a_fondation(self,ncolonne,nfondation):
        self.fondations[nfondation].placer_carte(self.colonnes[ncolonne].prendre_carte(1).defiler())