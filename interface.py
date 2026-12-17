from tkinter import *


class Interface:
    def __init__(self, fs=False):#Choisi si cest full screen ou pas (plus facile pour test en nn fs)
        self.root = Tk()
        self.root.title("Solitaire Matis Leo")
        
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
            
    def lancer(self):
        self.root.mainloop()

Interface().lancer()
