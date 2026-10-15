import pygame
import os
#definir la classe de projectile
class Projectile(pygame.sprite.Sprite):
    #definir le constructeur de cette classe
    def __init__(self, perso):
        super().__init__()
        self.velocity= 5
        dossier = os.path.dirname(os.path.abspath(__file__))
        chemin = os.path.join(dossier, "projectile.png") #rajouter le chemin du petit projectile dessiner 
        self.image = pygame.image.load(chemin)
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.x = perso.x + perso.taille
        self.rect.y= perso.y + perso.taille


    def move(self):
        self.rect.x += self.velocity
