import random
import pygame
import os 
from perso import Perso



class Endroit:
    def __init__(self, largeur, hauteur):

        pygame.init()

        self.largeur = largeur
        self.hauteur = hauteur

        self.fenetre = pygame.display.set_mode(
            (largeur, hauteur)
        )

        # Perso au milieu
        self.perso = Perso(
            largeur // 2,
            hauteur // 2
        )


ma_map = Endroit(2000, 1000)

class Mechant_moustique:
    def __init__(self, x, y):
        dossier = os.path.dirname(os.path.abspath(__file__))
        chemin = os.path.join(dossier, "moustique.png")

        self.image = pygame.image.load(chemin)
        self.x = x
        self.y = y

        self.vitesse = 9

        self.cible_x = random.randint(0, 2000 - self.image.get_width())
        self.cible_y = random.randint(0, 1000 - self.image.get_height())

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

en_cours = True
horloge = pygame.time.Clock()
while en_cours:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            en_cours = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                ma_map.perso.launch_projectile()

    # Récupérer les touches
    touches = pygame.key.get_pressed()

    # Déplacer le personnage
    ma_map.perso.deplacer(
        touches,
        ma_map.largeur,
        ma_map.hauteur
    )

    # Effacer l'écran
    ma_map.fenetre.fill((255, 255, 255))

    # Dessiner le personnage
    ma_map.perso.dessiner(ma_map.fenetre)

    #Déplacer le moustique
    moustique.deplacer()

    # Dessiner le moustique
    moustique.afficher(ma_map.fenetre)

    #Appliquer l'ensemble des images de mon groupe de projectile
    for projectile in ma_map.perso.all_projectile:
        projectile.move()
    ma_map.perso.all_projectile.draw(ma_map.fenetre)

    # Actualiser
    pygame.display.flip()

    #Limiter à 60 FPS
    horloge.tick(60)


pygame.quit()