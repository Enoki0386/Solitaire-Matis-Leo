from carte import Carte

class Plateau:
    def __init__(self):
        self.colonnes = 7
        self.carte = Carte()
    
    def cree_plateau(self):
        for i in range(7,1,-1):
            for j in range(1,8):
                pass