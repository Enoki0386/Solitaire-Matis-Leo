from plateau import Plateau

def defaire(self:Plateau):
    # ce fonction fait l'inverse du action le plus récent
        if self.actions.est_vide():
            return
        type_action, params = self.actions.depiler()
        
        if type_action == "tirer_du_pioche":
            # remise du carte du talon dans la pioche, en retournant le sens
            carte = self.talon.prendre_carte()   
            carte.set_sens(False)
            self.pioche.pile.empiler(carte)
            
        elif type_action == "talon_a_pioche":
            # remise de toutes les cartes de la pioche sur le talon,en rendant les cares visibles (car talon visible)
            cartes = []
            while not self.pioche.est_vide():
                cartes.append(self.pioche.tirer())
            for carte in reversed(cartes):
                carte.set_sens(True)
                self.talon.enfiler(carte)
                
        elif type_action == "talon_a_colonne":
            # à partir des paramètres, il enfile la dernière carte du ncolonne-ième colonne au talon
            ncolonne = params["ncolonne"]
            carte = self.colonnes[ncolonne].retirer_derniere()
            self.talon.enfiler(carte)
            
        elif type_action == "colonne_a_colonne":
            nc1, nc2, n = params["nc1"], params["nc2"], params["n"]
            col1 = self.colonnes[nc1]
            col2 = self.colonnes[nc2]
            if params.get("retournee", False):
                carte_revelee = col1.retirer_derniere()
                carte_revelee.set_sens(False)
                col1.cachee.empiler(carte_revelee)
            deplacees = []
            for _ in range(n):
                deplacees.append(col2.retirer_derniere())
            for carte in reversed(deplacees):
                col1.ajouter_carte_visible(carte)
                
        elif type_action == "fondation_a_colonne":
            # à partir des paramètres, il enfile la dernière carte du ncolonne-ième colonne au fondation
            nfondation = params["nfondation"]
            ncolonne = params["ncolonne"]
            carte = self.colonnes[ncolonne].retirer_derniere()
            self.fondations[nfondation].enfiler(carte)
            
        elif type_action == "colonne_a_fondation":
            # à partir des paramètres, il enfile la carte defilée du nfondation-ième fondation au ncolonne-ième colonne
            ncolonne = params["ncolonne"]
            nfondation = params["nfondation"]
            col = self.colonnes[ncolonne]

            # annule le retournement possible
            if params.get("retournee", False):
                carte_revelee = col.retirer_derniere()
                carte_revelee.set_sens(False)
                col.cachee.empiler(carte_revelee)

            # retire la carte de la fondation et la remet sur la colonne
            carte = self.fondations[nfondation].prendre_carte()
            col.ajouter_carte_visible(carte)
        
        elif type_action == "talon_a_fondation":
            # carte fondation revient à talon
            nfondation = params["nfondation"]
            carte = self.fondations[nfondation].prendre_carte()
            self.talon.enfiler(carte)

        else:
            raise ValueError(f"Action inconnue : {type_action}")