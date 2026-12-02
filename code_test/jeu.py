import pygame

pygame.init()

largeur_fenetre = 1080
hauteur_fenetre = 720
fenetre = pygame.display.set_mode((largeur_fenetre, hauteur_fenetre))
pygame.display.set_caption("Jeu NSI")

# Constantes :

largeur_personnage = 50
longueur_personnage = 100
velocite = 10
cout_sorts = 10
dernier_degat_temps = 0
delai_invincibilite = 1000
degats_ennemi = 10
sol = hauteur_fenetre - 100
x=largeur_fenetre/2
y=sol

# Programmation du saut
saut = False
gravite = 1
hauteur_saut = 16
# Attention il faut que la gravité soit un diviseur de hauteur_saut
velocite_saut = hauteur_saut

nb_fps_max = pygame.time.Clock()

objets = []




# Création des objets
class Objet :
    def __init__(self, x, y, largeur, longueur, image):
        self.x = x
        self.y = y
        self.largeur = largeur
        self.longueur = longueur
        self.image = image
        self.vitesse = velocite
        objets.append(self)

    # Apparence des objets
    def draw(self):
        fenetre.blit(pygame.transform.scale(self.image,(self.largeur,self.longueur)),(self.x,self.y))

    # Mouvement des objets
    def move(self):
        self.x += self.vitesse
        self.y += self.vitesse








# Creation des entités
class Entite(Objet) :
    def __init__(self, x, y, largeur, longueur, tileset,vitesse):
        super().__init__(x,y,largeur,longueur,None)
        self.vitesse = vitesse
        self.tileset = charger_tileset(tileset, 48, 48)
        #                             Nombre de pixels à changer selon la taille du perso.
        #                Etre sûr que l'image fait bien le bon nombre de pixels (48 pour 3 tiles de 16 pixels par exemple)
    def draw(self):
        image = pygame.transform.scale(self.tileset[0][0],(self.largeur,self.longueur))
        #                        Emplacement de l'image à utiliser dans le tileset
        fenetre.blit(image,(self.x,self.y))






# Creation du joueur
class Joueur(Entite) :
    def __init__(self, x, y, largeur, longueur, tileset, vitesse):
        super().__init__(x, y, largeur, longueur, tileset, vitesse)


        self.saut_roche = 7.5
        self.tous_les_projectiles = pygame.sprite.Group()
        self.mana = 100
        self.vie = 100
        self.bouclier = 0

    def lancer_projectile_feu(self):
        projectile_feu = ProjectileFeu(self.x + self.largeur, self.y + self.longueur//2,self)
        self.tous_les_projectiles.add(projectile_feu)
        self.mana -= cout_sorts

    def lancer_projectile_roche(self):
        projectile_roche = ProjectileRoche(self.x + self.largeur, self.y + self.longueur//2,self)
        self.tous_les_projectiles.add(projectile_roche)
        self.mana -= cout_sorts

    def lancer_projectile_air(self):
        projectile_air = ProjectileAir(self.x + self.largeur, self.y + self.longueur//2,self)
        self.tous_les_projectiles.add(projectile_air)
        self.mana -= cout_sorts

    def bouclier_eau(self):
        self.bouclier = 20
        print("Bouclier Activé")
        self.mana -= cout_sorts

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





# Objets :
joueur = Joueur(x,y,100,100, "images/Personnage.png",5)
objet_test = Objet(400,500,50,50,pygame.image.load("images/moustique.png"))


jeu = True
while jeu:

    touches = pygame.key.get_pressed()
# Définit le nombre d'images par secondes max, évite des bugs
    nb_fps_max.tick(60)

    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            jeu = False

        # Sorts :
        if evenement.type == pygame.KEYDOWN:
            if evenement.key == pygame.K_e and joueur.mana >= 10 :
                # Le sort air marche pas jsp pourquoi
                if touches[pygame.K_UP] :
                    joueur.lancer_projectile_air()

                elif touches[pygame.K_DOWN] and not saut :
                    joueur.bouclier_eau()

                elif touches[pygame.K_DOWN] and saut :
                    joueur.lancer_projectile_roche()

                elif not touches[pygame.K_UP] and not touches[pygame.K_DOWN] :
                    joueur.lancer_projectile_feu()

    rect_joueur = pygame.Rect(x,y,largeur_personnage,longueur_personnage)
    rect_ennemi = pygame.Rect(x,y,objet_test.largeur,objet_test.longueur)

    # Mouvement
    if touches[pygame.K_LEFT]:
        joueur.x -= joueur.vitesse
    if touches[pygame.K_RIGHT]:
        joueur.x += joueur.vitesse
    #    if touches[pygame.K_UP]:
    #        joueur.y -= joueur.vitesse
    #    if touches[pygame.K_DOWN]:
    #        joueur.y += joueur.vitesse


    # Couleur en RGB
    fenetre.fill((255,255,255))

    # Affichage de l'objet test
    objet_test.draw()
    # Affichage du joueur
    joueur.draw()

    # Recuperer les projectiles
    for projectile in joueur.tous_les_projectiles :
        projectile.move()

    # Affichage des projectiles
    joueur.tous_les_projectiles.draw(fenetre)

    # Collision (à tester quand ennemis seront ajoutés)
    if rect_joueur.colliderect(rect_ennemi):

        temps_actuel = pygame.time.get_ticks()

        if temps_actuel - dernier_degat_temps >= delai_invincibilite:
            if joueur.bouclier <= 0 :
                joueur.vie = joueur.vie - degats_ennemi
                print(joueur.vie, joueur.bouclier)

                dernier_degat_temps = temps_actuel
            else :
                joueur.bouclier = joueur.bouclier - degats_ennemi
                print(joueur.vie, joueur.bouclier)



    if joueur.vie <= 0 :
        jeu = False

    # Le Saut
    if touches[pygame.K_SPACE]:
        saut = True

    if saut :
        joueur.y -= velocite_saut
        velocite_saut -= gravite
        if velocite_saut < -hauteur_saut :
            saut = False
            velocite_saut = hauteur_saut
        # Ajouter les graphismes du perso qui saute

    # le perso ne peut pas sortir de l'écran
    if joueur.x < 0 :
        joueur.x = 0
    if joueur.y < 0 :
        joueur.y = 0
    if joueur.x > largeur_fenetre - joueur.largeur:
        joueur.x = largeur_fenetre - joueur.largeur
    if joueur.y > hauteur_fenetre - joueur.longueur:
        joueur.y = hauteur_fenetre - joueur.longueur
    # Mise à jour de l'écran
    pygame.display.update()


pygame.quit()