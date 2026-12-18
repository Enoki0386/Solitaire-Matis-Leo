from tkinter import *
from carte import Carte
from PIL import Image,ImageTk


class Interface:
    def __init__(self, fs=False):#Choisi si cest full screen ou pas (plus facile pour test en nn fs)
        self.couleurs_cartes = {1:'S',2:'B',3:'D',4:'O'}
        self.vals_cartes = {1:'ACE',11:'J',12:'Q',13:'K'}
        self.images = {}
        self.taille_images = None
        self.root = Tk()
        self.root.title("Solitaire Matis Leo")
        
        self.entete = Frame(self.root, bg='Black',height=40)
        self.entete.pack(side=TOP,fill=X)
        self.entete.pack_propagate(False)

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
        
        if not fs:
            tx = 0.7
            ty = 0.9
            sw = self.root.winfo_screenwidth()
            sh = self.root.winfo_screenheight()
            # Fenêtre = taille_ecran% de l'écran en x et y
            w = int(sw * tx)
            h = int(sh * ty)
            x = (sw - w) // 2
            y = (sh - h) // 2
            self.root.geometry(f"{w}x{h}+{x}+{y}")
        else:
            self.root.attributes("-fullscreen", True)
            # Quitter le plein écran avec Échap
            self.root.bind("<Escape>", lambda e: self.root.attributes("-fullscreen", False)) #permets de fermer le fs (je l'ai pris d'un site car je connais pas tkinter :/)
        
        self.canvas = Canvas(self.root, bg='#004225', highlightthickness=0)
        self.canvas.pack(fill=BOTH, expand=True)
        self.canvas.bind("<Configure>", self.dessiner_emplacement)
        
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
        
    def calcul_dimentsions(self):
        l = self.canvas.winfo_width() #prends la taille du canva comme ca c'est bien centrer et ca marche sur un peu tout les ecrant ou ya le canvas
        h = self.canvas.winfo_height() #au dessus ca prends la longueur ici la hauteur
        self.carte_l = min(l//9, h//8)
        self.carte_h = int(self.carte_l * 1.4) #taille officiel pour les carte de poker car cest un rectangle 6.35x8.89cm
        self.espace = (l-7*self.carte_l)//8
        self.pading_haut = 30
        self.pading_bas = self.pading_haut + self.carte_h + 30
        self.decalage = self.carte_h//6
        if self.taille_images != (self.carte_l, self.carte_h):
            self.images = {}
            self.taille_images = (self.carte_l, self.carte_h)
        
    def espace_colonnes(self, num_colonne): # ultra important car sert a bien dispatcher les casses pour que ca forme pas un gros tas il faut 2 fois l'espace + la largeure de la carte et i cest la ranger
        return self.espace + num_colonne *(self.carte_l + self.espace)
                
    def dessiner_emplacement(self,event=None):
        self.canvas.delete("emplacement")
        self.canvas.delete("carte")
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
            width=3,
            tags="emplacement"
        )
        
    def dessiner_carte(self,carte:Carte,x,y):
        if carte.get_sens():
            nom = self.carte_nom(carte)
        else:
            nom = 'Arriere.png'
        self.canvas.create_image(x,y,image=self.charger_image(nom),anchor='nw',tags='carte')
    
    def dessiner_colonnes(self, cartes, num_colonne):
        x = self.espace_colonnes(num_colonne)
        for i in range(len(cartes)):
            y = self.pading_bas + i*self.decalage
            self.dessiner_carte(cartes[i],x,y)
        
    def retour_arriere(self):
        pass
    
    def nouveau(self):
        pass

    def lancer(self):
        self.root.after(100,self.dessiner_emplacement)#after sert a attendre pour que tout charge et il n'y a pas de () car sinon ca lancerais la methode trop vite
        self.root.mainloop()
