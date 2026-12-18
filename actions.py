from erreurs import PileVideError, FileVideError
from pilefile import Pile, File
from carte import Carte , Paquet,Colonne , Visible
from plateau import Plateau

def defaire(self:Plateau):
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