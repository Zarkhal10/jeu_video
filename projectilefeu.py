import pygame



# Création du sort de Feu
class ProjectileFeu(pygame.sprite.Sprite):
    def __init__(self,x,y,joueur):
        super().__init__()
        self.vitesse = 15
        self.joueur = joueur
        self.image = pygame.image.load("images/projectile_feu.png")
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def supprimer(self):
        self.joueur.tous_les_projectiles.remove(self)

    def move(self):
        self.rect.x += self.vitesse

        if self.rect.x > largeur_fenetre :
            self.supprimer()

# Création du sort de Roche
class ProjectileRoche(pygame.sprite.Sprite):
    def __init__(self,x,y,joueur):
        super().__init__()
        self.vitesse = 15
        self.joueur = joueur
        self.image = pygame.image.load("images/projectile_feu.png")
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def supprimer(self):
        self.joueur.tous_les_projectiles.remove(self)

    def move(self):
        self.rect.y += self.vitesse

        if self.rect.y > hauteur_fenetre :
            self.supprimer()

# Création du sort d'Air
class ProjectileAir(pygame.sprite.Sprite):
    def __init__(self,x,y,joueur):
        super().__init__()
        self.vitesse = 15
        self.joueur = joueur
        self.image = pygame.image.load("images/projectile_feu.png")
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def supprimer(self):
        self.joueur.tous_les_projectiles.remove(self)

    def move(self):
        self.rect.y -= self.vitesse

        if self.rect.y < 0 :
            self.supprimer()

