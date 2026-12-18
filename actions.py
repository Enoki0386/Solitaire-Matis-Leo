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

    def sauvegarder_action(self, type_action, **params):
        # sauvegarde une action selon son type, avec ses paramètres s'il y en a
        self.actions.empiler((type_action, params))

    def defaire(self):
        # ce fonction fait l'inverse du action le plus récent
        if self.actions.est_vide():
            return
        type_action, params = self.actions.depiler()
        
        if type_action == "tirer_du_pioche":
            # remise du carte du talon dans la pioche, en retournant le sens
            carte = self.talon.tirer()
            carte.set_sens(False)
            self.pioche.pile.empiler(carte)
            
        elif type_action == "talon_a_pioche":
            # remise de toutes les cartes de la pioche sur le talon
            for i in range(self.pioche.pile.taille()):
                carte = self.pioche.tirer()
                carte.set_sens(True)
                self.talon.file.enfiler(carte)
                
        elif type_action == "talon_a_colonne":
            # à partir des paramètres, il enfile la carte defilée du ncolonne-ième colonne au talon
            carte = self.colonnes[params["ncolonne"]].visible.defiler()
            self.talon.file.enfiler(carte)
            
        elif type_action == "colonne_a_colonne":
            # à partir des paramètres, il enfile les carte defilées du nc2-ième colonne au colonne nc1
            nc1, nc2, n = params["nc1"], params["nc2"], params["n"]
            for i in range(n):
                self.colonnes[nc1].placer_carte(
                    self.colonnes[nc2].visible.defiler()
                )
                
        elif type_action == "fondation_a_colonne":
            # à partir des paramètres, il enfile la carte defilée du ncolonne-ième colonne au fondation
            carte = self.colonnes[params["ncolonne"]].visible.defiler()
            self.fondations[params["nfondation"]].placer_carte(carte)
            
        elif type_action == "colonne_a_fondation":
            # à partir des paramètres, il enfile la carte defilée du nfondation-ième fondation au ncolonne-ième colonne
            carte = self.fondations[params["nfondation"]].tirer()
            self.colonnes[params["ncolonne"]].placer_carte(carte)

    def tirer_du_pioche(self):
        self.talon.file.enfiler(self.pioche.tirer())
        self.talon.retourner_carte()
        self.sauvegarder_action("tirer_du_pioche")

    def talon_a_pioche(self):
        if self.pioche.est_vide():
            self.sauvegarder_action("talon_a_pioche")
            for i in range(self.talon.file.taille()):
                self.pioche.pile.empiler(self.talon.placer_sur_pioche())

    def talon_a_colonne(self,ncolonne):
        self.sauvegarder_action("talon_a_colonne", ncolonne=ncolonne)
        self.colonnes[ncolonne].visible.enfiler(self.talon.tirer())

    def colonne_a_colonne(self,nc1 , nc2,ncplaces):
        #on enfile ncplaces cartes du file visible du colonne nc1 à nc2
        self.sauvegarder_action("colonne_a_colonne", nc1=nc1, nc2=nc2, n=ncplaces)
        tmp = self.colonnes[nc1].prendre_carte(ncplaces)
        for i in range(ncplaces):
            self.colonnes[nc2].placer_carte(tmp.defiler())

    def fondation_a_colonne(self,nfondation,ncolonne):
        self.sauvegarder_action("fondation_a_colonne",nfondation=nfondation, ncolonne=ncolonne)
        self.colonnes[ncolonne].placer_carte(self.fondations[nfondation].tirer())

    def colonne_a_fondation(self,ncolonne,nfondation):
        self.sauvegarder_action("colonne_a_fondation",ncolonne=ncolonne, nfondation=nfondation)
        self.fondations[nfondation].placer_carte(self.colonnes[ncolonne].prendre_carte(1).defiler())