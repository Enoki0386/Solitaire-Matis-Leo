from tkinter import *
from tkinter import messagebox ,simpledialog

from PIL import Image, ImageTk

from actions import defaire
from carte import Carte
from plateau import Plateau
from pilefile import File


class Interface:
    def __init__(self, fs=False):#Choisi si cest full screen ou pas (plus facile pour test en nn fs)
        self.couleurs_cartes = {1:'S',2:'B',3:'D',4:'O'}
        self.vals_cartes = {1:'ACE',11:'J',12:'Q',13:'K'}
        self.images = {}
        self.victoire_affichee = False
        
        self.plateau = Plateau()
        
        self.root = Tk()
        self.root.title("Solitaire Matis Leo")
        self.root.resizable(False, False)
        
        if fs:
            self.root.attributes("-fullscreen", True)

        else:
            tx = 0.7
            ty = 0.9

            sw = self.root.winfo_screenwidth()
            sh = self.root.winfo_screenheight()

            w = int(sw * tx)
            h = int(sh * ty)

            x = (sw - w) // 2
            y = (sh - h) // 2

            self.root.geometry(f"{w}x{h}+{x}+{y}")
            
    
        self.entete = Frame(self.root, bg='Black',height=40)
        self.entete.pack(side=TOP,fill=X)
        self.entete.pack_propagate(False)
        
        self.retour = Button(self.entete, text='Annuler',command=self.retour_arriere)
        self.retour.pack(side=RIGHT, padx=10, pady=5)

        self.nouveau_jeu = Button(self.entete, text='Nouveau',command=self.nouveau)
        self.nouveau_jeu.pack(side=RIGHT, padx=10, pady=5)

        self.bouton_piocher = Button(self.entete, text='Piocher',command=self.action_piocher)
        self.bouton_piocher.pack(side=LEFT, padx=10, pady=5)

        self.bouton_deplacer = Button(self.entete, text='Déplacer',command=self.action_deplacer)
        self.bouton_deplacer.pack(side=LEFT, padx=10, pady=5)

        self.bouton_talon_colonne = Button(self.entete, text='Talon→Colonne',command=self.action_talon_colonne)
        self.bouton_talon_colonne.pack(side=LEFT, padx=10, pady=5)

        self.bouton_talon_fondation = Button(self.entete,text='Talon→Fondation',command=self.action_talon_fondation)
        self.bouton_talon_fondation.pack(side=LEFT, padx=10, pady=5)

        self.bouton_colonne_fondation = Button(self.entete,text='Colonne→Fondation',command=self.action_colonne_fondation)
        self.bouton_colonne_fondation.pack(side=LEFT, padx=10, pady=5)

        self.bouton_fondation_colonne = Button(self.entete,text='Fondation→Colonne',command=self.action_fondation_colonne)
        self.bouton_fondation_colonne.pack(side=LEFT, padx=10, pady=5)

        self.bouton_colonne_colonne = Button(self.entete,text='Colonne→Colonne',command=self.action_colonne_colonne)
        self.bouton_colonne_colonne.pack(side=LEFT, padx=10, pady=5)

        self.canvas = Canvas(self.root, bg='#004225', highlightthickness=0)
        self.canvas.pack(fill=BOTH, expand=True)
        self.canvas.bind("<Configure>", self.dessiner_emplacement)
        
        self.l = self.canvas.winfo_width() #prends la taille du canva comme ca c'est bien centrer et ca marche sur un peu tout les ecrant ou ya le canvas
        self.h = self.canvas.winfo_height() #au dessus ca prends la longueur ici la hauteur
        
        # Valeurs par défaut pour éviter les AttributeError avant le 1er layout
        self.carte_l = 80
        self.carte_h = 112
        self.espace = 10
        self.pading_haut = 30
        self.pading_bas = 30 + 112 + 30
        self.decalage = 112 // 6

    def verif_win(self):
        if self.plateau.partie_gagnee() and not self.victoire_affichee:
            self.victoire_affichee = True
            l = self.canvas.winfo_width()
            h = self.canvas.winfo_height()
            self.canvas.create_text(l // 2, h // 2,text='Victoire',fill='White',font=('Arial', 48, 'bold'),tags='victoire')
            messagebox.showinfo("Solitaire", "gg,bien joué!")
        
    def carte_nom(self, carte: Carte) -> str:
        couleur = self.couleurs_cartes[carte.couleur]
        val = self.vals_cartes.get(carte.valeur, str(carte.valeur))
        return f'{couleur}{val}.png'
        
    def charger_image(self,nom):
        if nom not in self.images:
            img = Image.open(f'images/{nom}')
            img = img.resize((self.carte_l,self.carte_h))
            self.images[nom] = ImageTk.PhotoImage(img)
        return self.images[nom]

    @staticmethod
    def _cartes_de_file(file: File) -> list:
        #renvoie une liste de cartes d'une File sans modif
        n = file.taille()
        tmp = []
        for _ in range(n):
            tmp.append(file.defiler())
        for c in tmp:
            file.enfiler(c)
        return tmp

    @staticmethod
    def _cartes_de_pile(pile) -> list:
        #renvoie une liste de cartes d'une Pile sans modif ; ordre: fond-sommet
        n = pile.taille()
        tmp = []
        for _ in range(n):
            tmp.append(pile.depiler())
        for c in reversed(tmp):
            pile.empiler(c)
        return list(reversed(tmp))
        
    def calcul_dimentsions(self):
        l = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if l <= 1 or h <= 1:
            return  # canvas pas encore affiché
        self.carte_l = min(l // 9, h // 8)
        self.carte_h = int(self.carte_l * 1.4)
        self.espace = (l - 7 * self.carte_l) // 8
        self.pading_haut = 30
        self.pading_bas = self.pading_haut + self.carte_h + 30
        self.decalage = self.carte_h // 6
        
    def espace_colonnes(self, num_colonne): # ultra important car sert a bien dispatcher les casses pour que ca forme pas un gros tas il faut 2 fois l'espace + la largeure de la carte et i cest la ranger
        return self.espace + num_colonne *(self.carte_l + self.espace)
                
    def dessiner_contour(self, x, y):
        self.canvas.create_rectangle(
            x, y,
            x + self.carte_l,
            y + self.carte_h,
            outline='#DEA193',
            width=3,
            tags="emplacement",
        )

    def dessiner_carte(self, carte: Carte, x, y):
        if carte.get_sens():
            nom = self.carte_nom(carte)
        else:
            nom = 'Arriere.png'
        self.canvas.create_image(
            x, y,
            image=self.charger_image(nom),
            anchor='nw',
            tags="carte",
        )

    def _dessiner_colonne_plateau(self, col, num_colonne):
        #dessine la partie cachée et puis la visible d'une colonne
        # cartes cachées au même endroit
        cachees = self._cartes_de_pile(col.cachee)
        x = self.espace_colonnes(num_colonne)
        if cachees:
            self.dessiner_carte(cachees[-1], x, self.pading_bas)
        # cartes visibles décalées les unes sous les autres
        visibles = self._cartes_de_file(col.visible)
        if not cachees and not visibles:
            return
        y0 = self.pading_bas if not cachees else self.pading_bas + self.decalage
        for i, carte in enumerate(visibles):
            y = y0 + i * self.decalage
            self.dessiner_carte(carte, x, y)

    def _dessiner_fondation(self, fondation, num_fondation):
        #dessine les cartes d'une fondation (empilées au même endroit).
        cartes = self._cartes_de_file(fondation.file)
        if not cartes:
            return
        x = self.espace_colonnes(num_fondation+3)
        self.dessiner_carte(cartes[-1], x, self.pading_haut)

    def _dessiner_talon(self):
        #dessine la carte du dessus du talon
        cartes = self._cartes_de_file(self.plateau.talon.file)
        if not cartes:
            return
        x = self.espace_colonnes(1)
        self.dessiner_carte(cartes[-1], x, self.pading_haut)

    def _dessiner_pioche(self):
        #dessine la carte du dessus de la pioche , cest à dire une carte cachée
        if self.plateau.pioche.est_vide():
            return
        x = self.espace_colonnes(0)
        self.dessiner_carte(Carte(1, 1, False), x, self.pading_haut)

    def dessiner_emplacement(self, event=None):
        #calcule les dimensions
        self.calcul_dimentsions()
        l = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if l <= 1 or h <= 1:
            return

        #efface tout
        self.canvas.delete("carte")
        self.canvas.delete("emplacement")
        self.canvas.delete("victoire")

        self.dessiner_contour(self.espace_colonnes(0), self.pading_haut)   #pioche
        self.dessiner_contour(self.espace_colonnes(1), self.pading_haut)   #talon
        for i in range(4):
            self.dessiner_contour(self.espace_colonnes(i + 3), self.pading_haut) #fondations

        #contours des 7 colonnes
        for i in range(7):
            self.dessiner_contour(self.espace_colonnes(i), self.pading_bas)

        #cartes
        self._dessiner_pioche()
        self._dessiner_talon()
        for i, fondation in enumerate(self.plateau.fondations):
            self._dessiner_fondation(fondation, i)
        for i, col in enumerate(self.plateau.colonnes):
            self._dessiner_colonne_plateau(col, i)

        self.verif_win()
    
    def _rafraichir(self):
        """Redessine après une action."""
        self.dessiner_emplacement()

    def _erreur(self, e):
        messagebox.showerror("Mouvement invalide", str(e))

    def action_piocher(self):
        try:
            self.plateau.tirer_du_pioche()
        except Exception as e:
            self._erreur(e)
            return
        self._rafraichir()

    def action_talon_colonne(self):
        if self.plateau.talon.est_vide():
            messagebox.showwarning("Talon vide", "Le talon est vide.")
            return
        # On récupère la carte du dessus pour info
        carte = self.plateau.talon.derniere_carte()
        ncol = simpledialog.askinteger(
            "Talon → Colonne",f"Carte : {carte.valeur} ({'noir' if carte.noir else 'rouge'})\n"
            f"Numéro de la colonne destination (1 à 7) :",minvalue=1, maxvalue=7)
        if ncol is None:
            return
        try:
            self.plateau.talon_a_colonne(ncol - 1)
        except Exception as e:
            self._erreur(e)
            return
        self._rafraichir()

    def action_talon_fondation(self):
        #demande fondation destinée
        if self.plateau.talon.est_vide():
            messagebox.showwarning("Talon vide", "Le talon est vide.")
            return
        carte = self.plateau.talon.derniere_carte()
        nfond = simpledialog.askinteger("Talon → Fondation",f"Carte : {carte.valeur} ({'noir' if carte.noir else 'rouge'})\n"f"Fondation destination (1 à 4) :",minvalue=1, maxvalue=4)
        if nfond is None:
            return
        try:
            self.plateau.talon_a_fondation(nfond - 1)
        except Exception as e:
            self._erreur(e)
            return
        self._rafraichir()

    def action_colonne_fondation(self):
        ncol = simpledialog.askinteger("Colonne → Fondation","Colonne source (1 à 7) :",minvalue=1, maxvalue=7)
        if ncol is None:
            return
        nfond = simpledialog.askinteger("Colonne → Fondation","Fondation destination (1 à 4) :",minvalue=1, maxvalue=4)
        if nfond is None:
            return
        try:
            self.plateau.colonne_a_fondation(ncol - 1, nfond - 1)
        except Exception as e:
            self._erreur(e)
            return
        self._rafraichir()

    def action_fondation_colonne(self):
        """Fondation → Colonne : demande fondation source et colonne."""
        nfond = simpledialog.askinteger("Fondation → Colonne","Fondation source (1 à 4) :",minvalue=1, maxvalue=4)
        if nfond is None:
            return
        ncol = simpledialog.askinteger("Fondation → Colonne","Colonne destination (1 à 7) :",minvalue=1, maxvalue=7)
        if ncol is None:
            return
        try:
            self.plateau.fondation_a_colonne(nfond - 1, ncol - 1)
        except Exception as e:
            self._erreur(e)
            return
        self._rafraichir()

    def action_colonne_colonne(self):
        """Colonne → Colonne : demande source, destination et nombre de cartes."""
        nc1 = simpledialog.askinteger("Colonne → Colonne","Colonne source (1 à 7) :",minvalue=1, maxvalue=7)
        if nc1 is None:
            return
        nc2 = simpledialog.askinteger("Colonne → Colonne","Colonne destination (1 à 7) :",minvalue=1, maxvalue=7)
        if nc2 is None:
            return
        col = self.plateau.colonnes[nc1 - 1]
        maxi = col.visible.taille()
        if maxi == 0:
            messagebox.showwarning("Colonne vide", "La colonne source est vide.")
            return
        ncplaces = simpledialog.askinteger("Colonne → Colonne",f"Nombre de cartes à déplacer (1 à {maxi}) :",minvalue=1, maxvalue=maxi)
        if ncplaces is None:
            return
        try:
            self.plateau.colonne_a_colonne(nc1 - 1, nc2 - 1, ncplaces)
        except Exception as e:
            self._erreur(e)
            return
        self._rafraichir()

    def action_deplacer(self):
        """Bouton générique : demande le type de déplacement."""
        # On peut rediriger vers le bon bouton, ou afficher un menu.
        # Ici, on affiche un message pour guider l'utilisateur.
        messagebox.showinfo(
            "Déplacer",
            "Utilise les boutons dédiés :\n"
            "- Talon → Colonne\n"
            "- Colonne → Fondation\n"
            "- Fondation → Colonne\n"
            "- Colonne → Colonne")

    
    def nouveau(self):
        self.plateau = Plateau()
        self.victoire_affichee = False
        self.images.clear()
        self.dessiner_emplacement()

    def retour_arriere(self):
        if not self.plateau.actions.est_vide():
            defaire(self.plateau)
            self.dessiner_emplacement()

    def lancer(self):
        self.root.after(100, self.dessiner_emplacement)
        self.root.mainloop()