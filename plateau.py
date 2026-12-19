from carte import Carte, Colonne, Paquet, Visible
from erreurs import FileVideError, MouvementInvalideError, PileVideError
from pilefile import File, Pile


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
            for _ in range(i):
                c.ajouter_carte_cachee(self.pioche.tirer())
            c.retourner_carte()

    def sauvegarder_action(self, type_action, **params):
        # sauvegarde une action selon son type, avec ses paramètres s'il y en a
        self.actions.empiler((type_action, params))

    def annul_action(self):
        self.defaire(self)

    def tirer_du_pioche(self):
        if not self.pioche.est_vide():
            self.talon.placer_carte(self.pioche.tirer())
            self.talon.retourner_carte()
            self.sauvegarder_action("tirer_du_pioche")
        else:
            self.talon_a_pioche()

    def talon_a_pioche(self):
        if self.pioche.est_vide():
            self.sauvegarder_action("talon_a_pioche")
            for i in range(self.talon.file.taille()):
                self.pioche.pile.empiler(self.talon.placer_sur_pioche())

    def talon_a_colonne(self,ncolonne):
        tmp = self.talon.tirer()
        if tmp.noir != self.colonnes[ncolonne].derniere_visible().noir and tmp.valeur == self.colonnes[ncolonne].derniere_visible().valeur-1:
            self.sauvegarder_action("talon_a_colonne", ncolonne=ncolonne)
            self.colonnes[ncolonne].visible.enfiler(tmp)
        else:
            self.talon.placer_carte(tmp)
            raise MouvementInvalideError

    def colonne_a_colonne(self,nc1 , nc2,ncplaces):
        #on enfile ncplaces cartes du file visible du colonne nc1 à nc2
        tmp = self.colonnes[nc1].prendre_carte(ncplaces)
        if tmp.sommet().noir != self.colonnes[nc2].derniere_visible().noir and tmp.sommet().valeur == self.colonnes[nc2].derniere_visible().valeur-1:
            self.sauvegarder_action("colonne_a_colonne", nc1=nc1, nc2=nc2, n=ncplaces)
            for i in range(ncplaces):
                self.colonnes[nc2].placer_carte(tmp.defiler())
        else:
            for i in range(ncplaces):
                self.colonnes[nc1].placer_carte(tmp.defiler())
            raise MouvementInvalideError
        

    def fondation_a_colonne(self,nfondation,ncolonne):
        tmp = self.fondations[nfondation].tirer()
        if tmp.noir !=  self.colonnes[ncolonne].derniere_visible().noir and tmp.valeur !=  self.colonnes[ncolonne].derniere_visible().valeur -1:
            self.sauvegarder_action("fondation_a_colonne",nfondation=nfondation, ncolonne=ncolonne)
            self.colonnes[ncolonne].placer_carte(tmp)
        else:
            self.fondations[nfondation].placer_carte(tmp)
            raise MouvementInvalideError


    def colonne_a_fondation(self,ncolonne,nfondation):
        tmp:Carte = self.colonnes[ncolonne].prendre_carte(1).defiler()
        if self.fondations[nfondation].file.sommet().couleur == tmp.couleur and self.fondations[nfondation].file.sommet().valeur == tmp.valeur-1:
            self.sauvegarder_action("colonne_a_fondation",ncolonne=ncolonne, nfondation=nfondation)
            self.fondations[nfondation].placer_carte(tmp)
        else:
            self.colonnes[ncolonne].placer_carte(tmp)
            raise MouvementInvalideError
    
    def partie_gagnee(self) -> bool:
        return all(fondation.taille() == 13 for fondation in self.fondations)
