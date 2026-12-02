import pygame
from projectile import Projectile
from pouvoirs import ProjectileFeu, ProjectileRoche, ProjectileAir

# Charge les différentes positions du personnage
def charger_tileset(nom_fichier, largeur, longueur):
    image = pygame.image.load(nom_fichier).convert_alpha()
    image_largeur, image_longueur = image.get_size()
    tileset = []
    for tile_x in range (0,image_largeur//largeur):
        ligne = []
        tileset.append(ligne)
        for tile_y in range (0,image_longueur//longueur):
            rect = (tile_x * largeur, tile_y * longueur, largeur, longueur)
            ligne.append(image.subsurface(rect))
    return tileset

class Perso(pygame.sprite.Sprite):
    def __init__(self, x, y, largeur, longueur, tileset, vitesse):
        super().__init__()
        self.tous_les_projectiles = pygame.sprite.Group()
        self.mana = 100
        self.vie_max = 100
        self.vie = 100
        self.bouclier = 0
        self.x = x
        self.y = y+250
        self.all_projectile = pygame.sprite.Group()
        self.taille = 30
        self.vitesse = vitesse
        self.cout_sorts = 10
        self.image = charger_tileset(tileset, 48, 48)
        self.longueur = longueur
        self.largeur = largeur
        self.saut = False
        self.gravite = 1.5
        self.hauteur_saut = 15
        self.velocite_saut = 0
        self.au_sol = False


    def commencer_saut(self):
        if self.au_sol:
            self.velocite_saut = -self.hauteur_saut
            self.au_sol = False

    def actualiser_saut(self, sol_y):
        if self.saut:
            self.y -= self.velocite_saut
            self.velocite_saut -= self.gravite

        if self.velocite_saut < -self.hauteur_saut:
            self.saut = False
            self.velocite_saut = self.hauteur_saut

        if not self.au_sol:
            self.velocite_saut += self.gravite
        self.y += self.velocite_saut

        if self.y + self.longueur >= sol_y:
            self.y = sol_y - self.longueur
            self.velocite_saut = 0
            self.au_sol = True

    def dessiner(self, fenetre, camera_x=0, camera_y=0):
        image = pygame.transform.scale(
            self.image[0][0],
            (self.largeur, self.longueur)
        )

        fenetre.blit(
            image,
            (self.x - camera_x, self.y - camera_y)
        )

    def deplacer(self, touches, largeur, hauteur):
    
            if touches[pygame.K_RIGHT]:
                self.x += self.vitesse
    
            if touches[pygame.K_LEFT]:
                self.x -= self.vitesse


    def lancer_projectile_feu(self):
        x_depart = self.x + self.largeur // 2
        y_depart = self.y + self.longueur // 2
        projectile_feu = ProjectileFeu(x_depart, y_depart, self)
        self.tous_les_projectiles.add(projectile_feu)
        self.mana -= self.cout_sorts

    def lancer_projectile_roche(self):
        projectile_roche = ProjectileRoche(self.x + self.largeur, self.y + self.longueur//2,self)
        self.tous_les_projectiles.add(projectile_roche)
        self.mana -= self.cout_sorts

    def lancer_projectile_air(self):
        projectile_air = ProjectileAir(self.x + self.largeur, self.y + self.longueur//2,self)
        self.tous_les_projectiles.add(projectile_air)
        self.mana -= self.cout_sorts

    def bouclier_eau(self):
        self.bouclier = 20
        print("Bouclier Activé")
        self.mana -= self.cout_sorts