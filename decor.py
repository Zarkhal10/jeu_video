import pygame
import os
from perso import Perso

class Endroit:
    def __init__(self, largeur, hauteur):

        pygame.init()

        self.largeur = largeur
        self.hauteur = hauteur

        self.fenetre = pygame.display.set_mode(
            (largeur, hauteur))
        image=pygame.image.load("images/decorforet.png").convert()
        
        self.decor = pygame.transform.scale(image, (image.get_width()*3, image.get_height()*3))

        dossier = os.path.dirname(os.path.abspath(__file__))
        chemin = os.path.join(dossier, "images/Personnage.png")

        # Perso au milieu
        self.perso = Perso(
            largeur//2,
            hauteur//2,
            100,
            100,
            chemin,
            10
        )

    def dessiner(self):
        self.fenetre.blit(self.decor,(0,0))
        self.perso.dessiner(self.fenetre)
        pygame.display.flip()