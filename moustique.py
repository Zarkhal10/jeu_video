import pygame
import os
import random


class Mechant_moustique:
    def __init__(self, x, y):
        dossier = os.path.dirname(os.path.abspath(__file__))
        chemin = os.path.join(dossier, "images/moustique.png")

        self.health=100
        self.max_health=100
        self.image = pygame.image.load(chemin)
        self.x = x
        self.y = y

        self.vitesse = 9

        self.cible_x = random.randint(0, 2000 - self.image.get_width())
        self.cible_y = random.randint(0, 1000 - self.image.get_height())

    def update_barre_de_vie(self, surface):
        #definir une couleur pour la barre de vie (vert)
        barre_couleur = (111, 210, 46)

        #definir la position, la largeur et l'épaisseur de notre jauge de vie
        position_barre = [self.x, self.y-10, self.health, 5]

        #dessiner la barre de vie
        pygame.draw.rect(surface, barre_couleur, position_barre)

    def afficher(self, fenetre):
        fenetre.blit(self.image, (self.x, self.y))

    def deplacer(self):
        # Déplacement horizontal
        if abs(self.cible_x - self.x) > self.vitesse:
            if self.x < self.cible_x:
                self.x += self.vitesse
            else:
                self.x -= self.vitesse
        # Déplacement vertical
        if abs(self.cible_y - self.y) > self.vitesse:
            if self.y < self.cible_y:
                self.y += self.vitesse
            else:
                self.y -= self.vitesse

        # Choisir une nouvelle cible quand il est arrivé
        if (abs(self.cible_x - self.x) <= self.vitesse
                and abs(self.cible_y - self.y) <= self.vitesse):
            self.cible_x = random.randint(
                0, 2000 - self.image.get_width()
            )
            self.cible_y = random.randint(
                0, 1000 - self.image.get_height()
            )
moustique = Mechant_moustique(200, 150)

