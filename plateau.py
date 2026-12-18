from erreurs import PileVideError, FileVideError
from pilefile import Pile, File
from carte import Carte , Paquet,Colonne , Visible
from actions import defaire

class Plateau:
    
    def __init__(self):
        self.pioche = Paquet()
        self.talon = Visible()
        self.colonnes = [Colonne() for i in range(7)] 
        self.fondations = [Visible() for i in range(4)] 
        self.actions = Pile()
        self.distribution_initiale()

    def distribution_initiale(self):
        for c , i in self.colonnes , range(1,8):
            for x in range(i):
                c.ajouter_carte_cachee(self.pioche.tirer())
            c.retourner_carte()

    def sauvegarder_action(self, type_action, **params):
        # sauvegarde une action selon son type, avec ses paramètres s'il y en a
        self.actions.empiler((type_action, params))

    def annul_action(self):
        self.defaire()

    def tirer_du_pioche(self):
        self.talon.placer_carte(self.pioche.tirer())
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
