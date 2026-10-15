import pygame
from projectile import Projectile

class Perso(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.all_projectile = pygame.sprite.Group()
        self.taille = 30
        self.vitesse = 10


    def launch_projectile(self):
        #créer une nouvellle instance de la classe projectile
        self.all_projectile.add(Projectile(self))

    def dessiner(self, fenetre):
            pygame.draw.rect(
                fenetre,
                (0, 0, 0),
                (self.x, self.y, self.taille, self.taille)
            )
    
    def deplacer(self, touches, largeur, hauteur):
    
            if touches[pygame.K_RIGHT]:
                self.x += self.vitesse
    
            if touches[pygame.K_LEFT]:
                self.x -= self.vitesse
    
            if touches[pygame.K_UP]:
                self.y -= self.vitesse
    
            if touches[pygame.K_DOWN]:
                self.y += self.vitesse
    
            # Empêcher le perso de sortir de la fenêtre
            if self.x < 0:
                self.x = 0
    
            if self.y < 0:
                self.y = 0
    
            if self.x + self.taille > largeur:
                self.x = largeur - self.taille
    
            if self.y + self.taille > hauteur:
                self.y = hauteur - self.taille