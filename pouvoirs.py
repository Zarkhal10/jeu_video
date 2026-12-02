import pygame
import os


# Création du sort de Feu
class ProjectileFeu(pygame.sprite.Sprite):
    def __init__(self,x,y,perso):
        super().__init__()
        self.vitesse = 15
        self.perso = perso
        dossier = os.path.dirname(os.path.abspath(__file__))
        chemin = os.path.join(dossier, "images/projectile_feu.png")
        self.image = pygame.image.load(chemin).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.hauteur_fenetre = 1200
        self.largeur_fenetre = 1500

    def supprimer(self):
        self.perso.tous_les_projectiles.remove(self)

    def move(self):
        self.rect.x += self.vitesse

        if self.rect.x > self.largeur_fenetre :
            self.supprimer()

# Création du sort de Roche
class ProjectileRoche(pygame.sprite.Sprite):
    def __init__(self,x,y,perso):
        super().__init__()
        self.vitesse = 15
        self.perso = perso
        dossier = os.path.dirname(os.path.abspath(__file__))
        chemin = os.path.join(dossier, "images/projectile_feu.png")
        self.image = pygame.image.load(chemin).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.hauteur_fenetre = 1200

    def supprimer(self):
        self.perso.tous_les_projectiles.remove(self)

    def move(self):
        self.rect.y += self.vitesse

        if self.rect.y > self.hauteur_fenetre :
            self.supprimer()

# Création du sort d'Air
class ProjectileAir(pygame.sprite.Sprite):
    def __init__(self,x,y,perso):
        super().__init__()
        self.vitesse = 15
        self.perso = perso
        dossier = os.path.dirname(os.path.abspath(__file__))
        chemin = os.path.join(dossier, "images/projectile_feu.png")
        self.image = pygame.image.load(chemin).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    def supprimer(self):
        self.perso.tous_les_projectiles.remove(self)

    def move(self):
        self.rect.y -= self.vitesse

        if self.rect.y < 0 :
            self.supprimer()