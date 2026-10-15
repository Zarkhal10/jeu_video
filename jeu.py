import pygame

pygame.init()

fenetre = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Jeu NSI")


x=640
y=360
largeur_personnage = 50
longueur_personnage = 100
vitesse = 10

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
        self.vitesse = vitesse
        objets.append(self)

    # Apparence des objets
    def draw(self):
        fenetre.blit(pygame.transform.scale(self.image,(self.largeur,self.longueur)),(self.x,self.y))

    # Mouvement des objets
    def move(self):
        self.x += self.vitesse
        self.y += self.vitesse

# Objets :
objet_test = Objet(320,180,50,50, pygame.image.load("C:/Users/Christophe/PycharmProjects/jeu_video/images/ennemi_test.png"))

# Creation des entités
class Entite(Objet) :
    def __init__(self, x, y, largeur, longueur, image, tileset,vitesse):
        super().__init__(x,y,largeur,longueur,image,None)
        self.vitesse = vitesse
        self.tileset = charger_tileset(tileset, 16, 16)
        #                             Nombre de pixels à changer selon la taille du perso.
        #                Etre sûr que l'image fait bien le bon nombre de pixels (48 pour 3 tiles par exemple)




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




jeu = True
while jeu:
    # Couleur en RGB
    fenetre.fill((255,255,255))

    # Affichage de l'objet test
    objet_test.draw()

    # La fenêtre, x=0 et y=0 correspond au coin en haut à gauche
    pygame.draw.rect(fenetre, (0,0,0), (x,y,largeur_personnage,longueur_personnage))

    # Mouvement
    touches = pygame.key.get_pressed()
    if touches[pygame.K_LEFT] :
        x-=vitesse
    if touches[pygame.K_RIGHT]:
        x += vitesse
    if touches[pygame.K_UP] :
        y-=vitesse
    if touches[pygame.K_DOWN] :
        y+=vitesse

    # Définit le nombre d'images par secondes max, évite des bugs
    nb_fps_max.tick(60)
    # Mise à jour de l'écran
    pygame.display.update()


    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            jeu = False

pygame.quit()