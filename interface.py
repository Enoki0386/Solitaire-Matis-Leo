from tkinter import *
from tkinter import messagebox

from PIL import Image, ImageTk

from actions import defaire
from carte import Carte
from plateau import Plateau


class Interface:
    def __init__(self, fs=False):#Choisi si cest full screen ou pas (plus facile pour test en nn fs)
        self.couleurs_cartes = {1:'S',2:'B',3:'D',4:'O'}
        self.vals_cartes = {1:'ACE',11:'J',12:'Q',13:'K'}
        self.images = {}
        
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
        
        self.canvas = Canvas(self.root, bg='#004225', highlightthickness=0)
        self.canvas.pack(fill=BOTH, expand=True)
        self.canvas.bind("<Configure>", self.dessiner_emplacement)
        
        self.l = self.canvas.winfo_width() #prends la taille du canva comme ca c'est bien centrer et ca marche sur un peu tout les ecrant ou ya le canvas
        self.h = self.canvas.winfo_height() #au dessus ca prends la longueur ici la hauteur
        
        self.retour = Button(
            self.entete,
            text='Annuler',
            command=self.retour_arriere
        )
        self.retour.pack(side=RIGHT,padx=10,pady=5)
        
        self.nouveau_jeu = Button(
            self.entete,
            text='Nouveau',
            command=self.nouveau
        )
        self.nouveau_jeu.pack(side=RIGHT,padx=10,pady=5)
    def verif_win(self):
        if self.plateau.partie_gagnee():
            self.canvas.create_text(
                self.l//2,
                self.h//2,
                text='Victoire',
                fill='White',
                font=('Arial',48,'bold'),
                tags='victoire'            
            )
            messagebox.showinfo("solitaire","bravo cest gagnee")
        
    def carte_nom(self,carte)-> str: #sert a renvoyer le nom du fichier 
        couleur = self.couleurs_cartes[carte.couleur]
        val = self.vals_cartes.get(carte.valeur, str(carte.valeur))
        return f'{couleur}{val}.png'
        
    def charger_image(self,nom):
        if nom not in self.images:
            img = Image.open(f'images/{nom}')
            img = img.resize((self.carte_l,self.carte_h))
            self.images[nom] = ImageTk.PhotoImage(img)
        return self.images[nom]
    
    def dessiner_carte(self,carte:Carte,x,y):
        if carte.get_sens():
            nom = self.carte_nom(carte)
        else:
            nom = 'Arriere.png'
        self.canvas.create_image(x,y,image=self.charger_image(nom),anchor='nw')
        
    def dessiner_colonnes(self, cartes, num_colonne):
        x = self.espace_colonnes(num_colonne)
        for i in range(len(cartes)):
            y = self.pading_bas + i*self.decalage
            self.dessiner_carte(cartes[i],x,y)
        
    def calcul_dimentsions(self):
        self.carte_l = min(self.l//9, self.h//8)
        self.carte_h = int(self.carte_l * 1.4) #taille officiel pour les carte de poker car cest un rectangle 6.35x8.89cm
        
        self.espace = (self.l-7*self.carte_l)//8
        
        self.pading_haut = 30
        self.pading_bas = self.pading_haut + self.carte_h + 30
        self.decalage = self.carte_h//6
        
    def espace_colonnes(self, num_colonne): # ultra important car sert a bien dispatcher les casses pour que ca forme pas un gros tas il faut 2 fois l'espace + la largeure de la carte et i cest la ranger
        return self.espace + num_colonne *(self.carte_l + self.espace)
                
    def dessiner_emplacement(self,event=None):
        self.calcul_dimentsions()
        for i in [0,1,3,4,5,6]:
            self.dessiner_contour(self.espace_colonnes(i),self.pading_haut)
        for i in range(7):
            self.dessiner_contour(self.espace_colonnes(i),self.pading_bas)
            
    def dessiner_contour(self,x,y):
        self.canvas.create_rectangle(
            x, y,
            x + self.carte_l,
            y + self.carte_h,
            outline='#DEA193',
            width=3
        )
        
    def nouveau(self):
        if self.plateau is None:
            return
        self.plateau = Plateau()
        self.images.clear()
        self.dessiner_emplacement()
        self.canvas.delete("victoire")

    def retour_arriere(self):
        if self.plateau is None:
            return
        if not self.plateau.actions.est_vide():
            defaire(self.plateau)
            self.dessiner_emplacement()

    def lancer(self):
        def demarrage():
            self.dessiner_emplacement()
            cartes = [Carte(1, 5), Carte(2, 9), Carte(3, 4), Carte(4, 12, True)]
            self.dessiner_colonnes(cartes, 0)
        self.root.after(100, demarrage)
        self.root.mainloop()