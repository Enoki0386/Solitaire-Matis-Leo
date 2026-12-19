from erreurs import PileVideError, FileVideError , MouvementInvalideError
from pilefile import Pile, File
from carte import Carte , Paquet,Colonne , Visible

"""par leo"""
class Plateau:
    
    def __init__(self):
        self.pioche = Paquet()
        self.talon = Visible()
        self.colonnes = [Colonne() for i in range(7)] 
        self.fondations = [Visible() for i in range(4)] 
        self.actions = Pile()
        self.distribution_initiale()

    def distribution_initiale(self):
        for c, i in zip(self.colonnes, range(1, 8)):
            for _ in range(i):
                c.ajouter_carte_cachee(self.pioche.tirer())
            c.retourner_carte()

    def sauvegarder_action(self, type_action, **params):
        # sauvegarde une action selon son type, avec ses paramètres s'il y en a
        self.actions.empiler((type_action, params))

    @staticmethod
    def _peut_poser_sur_colonne(carte: Carte, colonne: Colonne) -> bool:
        cible = colonne.derniere_carte()
        if cible is None:
            return carte.valeur == 13
        return (carte.noir != cible.noir) and (carte.valeur == cible.valeur - 1)

    @staticmethod
    def _peut_poser_sur_fondation(carte: Carte, fondation: Visible) -> bool:
        cible = fondation.derniere_carte()
        if cible is None:
            return carte.valeur == 1
        return (carte.couleur == cible.couleur) and (carte.valeur == cible.valeur + 1)

    def annul_action(self):
        from actions import defaire
        defaire(self)

    def tirer_du_pioche(self):
        if not self.pioche.est_vide():
            carte = self.pioche.tirer()
            carte.set_sens(True)
            self.talon.enfiler(carte)
            self.sauvegarder_action("tirer_du_pioche")
        else:
            self.talon_a_pioche()

    def talon_a_pioche(self):
        self.sauvegarder_action("talon_a_pioche")
        cartes = Pile()
        while not self.talon.est_vide():
            cartes.empiler(self.talon.placer_sur_pioche())
        while not cartes.est_vide():
            self.pioche.pile.empiler(cartes.depiler())

    def talon_a_colonne(self,ncolonne):
        if self.talon.est_vide():
            raise MouvementInvalideError("Talon vide")
        carte = self.talon.prendre_carte()
        if not self._peut_poser_sur_colonne(carte, self.colonnes[ncolonne]):
            self.talon.enfiler(carte)   # remettre la carte dans le talon
            raise MouvementInvalideError("Mouvement talon→colonne interdit")
        self.colonnes[ncolonne].ajouter_carte_visible(carte)
        self.sauvegarder_action("talon_a_colonne", ncolonne=ncolonne)

    def colonne_a_colonne(self,nc1 , nc2, ncplaces):
        #on enfile ncplaces cartes du file visible du colonne nc1 à nc2
        if nc1 == nc2:
            raise MouvementInvalideError("Source = destination")
        col = self.colonnes[nc1]
        if ncplaces <= 0 or ncplaces > col.visible.taille():
            raise MouvementInvalideError("Nombre de cartes invalide")

        # tmp est une file
        tmp = col.prendre_carte(ncplaces)
        # sa première carte est celle qui doit être comparée
        premiere = tmp.sommet()
        # On remet tout en place pour valider avant de vraiment déplacer
        while not tmp.est_vide():
            col.visible.enfiler(tmp.defiler())

        if not self._peut_poser_sur_colonne(premiere, self.colonnes[nc2]):
            raise MouvementInvalideError

        deplacees = col.prendre_carte(ncplaces)
        while not deplacees.est_vide():
            self.colonnes[nc2].ajouter_carte_visible(deplacees.defiler())

        retournee = col.retourner_si_besoin()
        self.sauvegarder_action("colonne_a_colonne",nc1=nc1, nc2=nc2, n=ncplaces, retournee=retournee)

    def fondation_a_colonne(self,nfondation,ncolonne):
        #on enfile la derniere carte du file du nfondation-ième fondation au n-ième colonne
        fondation = self.fondations[nfondation]
        if fondation.est_vide():
            raise MouvementInvalideError("Fondation vide")
        carte = fondation.prendre_carte()
        if not self._peut_poser_sur_colonne(carte, self.colonnes[ncolonne]):
            fondation.enfiler(carte)
            raise MouvementInvalideError("Mouvement fondation→colonne interdit")
        self.colonnes[ncolonne].ajouter_carte_visible(carte)
        self.sauvegarder_action("fondation_a_colonne",nfondation=nfondation,ncolonne=ncolonne)


    def colonne_a_fondation(self,ncolonne,nfondation):
        col = self.colonnes[ncolonne]
        if col.visible.est_vide():
            raise MouvementInvalideError("Colonne vide")
        carte = col.retirer_derniere()
        if not self._peut_poser_sur_fondation(carte, self.fondations[nfondation]):
            col.ajouter_carte_visible(carte)
            raise MouvementInvalideError("Mouvement colonne→fondation interdit")
        self.fondations[nfondation].enfiler(carte)
        retournee = col.retourner_si_besoin()
        self.sauvegarder_action("colonne_a_fondation",ncolonne=ncolonne, nfondation=nfondation, retournee=retournee)

    def talon_a_fondation(self, nfondation):
        if self.talon.est_vide():
            raise MouvementInvalideError("Talon vide")
        carte = self.talon.prendre_carte()
        if not self._peut_poser_sur_fondation(carte, self.fondations[nfondation]):
            self.talon.enfiler(carte)   # remettre la carte dans le talon
            raise MouvementInvalideError("Mouvement talon→fondation interdit")
        self.fondations[nfondation].enfiler(carte)
        self.sauvegarder_action("talon_a_fondation", nfondation=nfondation)

    def partie_gagnee(self) -> bool:
        return all(fondation.taille() == 13 for fondation in self.fondations)
