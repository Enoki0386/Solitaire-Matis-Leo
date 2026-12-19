from erreurs import PileVideError, FileVideError , MouvementInvalideError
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
        for c , i in self.colonnes , [j for j in range(1,8)]:
            for x in range(i):
                c.ajouter_carte_cachee(self.pioche.tirer())
            c.retourner_carte()

    def sauvegarder_action(self, type_action, **params):
        # sauvegarde une action selon son type, avec ses paramètres s'il y en a
        self.actions.empiler((type_action, params))

    def annul_action(self):
        self.defaire()

    def tirer_du_pioche(self):
        if not self.pioche.est_vide():
            # code
            self.sauvegarder_action("tirer_du_pioche")
        else:
            self.talon_a_pioche()

    def talon_a_pioche(self):
        self.sauvegarder_action("talon_a_pioche")
        #code

    def talon_a_colonne(self,ncolonne):
        if self == 'condition':
            self.sauvegarder_action("talon_a_colonne", ncolonne=ncolonne)
            #code
        else:
            #code
            raise MouvementInvalideError

    def colonne_a_colonne(self,nc1 , nc2,ncplaces):
        #on enfile ncplaces cartes du file visible du colonne nc1 à nc2
        if self == 'condition':
            self.sauvegarder_action("colonne_a_colonne", nc1=nc1, nc2=nc2, n=ncplaces)
            #code
        else:
            #code
            raise MouvementInvalideError
        

    def fondation_a_colonne(self,nfondation,ncolonne):
        #on enfile la derniere carte du file du nfondation-ième fondation au n-ième colonne
        if self == 'condition':
            self.sauvegarder_action("fondation_a_colonne",nfondation=nfondation, ncolonne=ncolonne)
            #code
        else:
            #code
            raise MouvementInvalideError


    def colonne_a_fondation(self,ncolonne,nfondation):
        if self == 'condition':
            self.sauvegarder_action("colonne_a_fondation",ncolonne=ncolonne, nfondation=nfondation)
            #code
        else:
            #code
            raise MouvementInvalideError
    
    def partie_gagnee(self) -> bool:
        return all(fondation.taille() == 13 for fondation in self.fondations)
