import pygame

pygame.init()

# Création d'une fenêtre de 800x600 pixels
fenetre = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mon premier jeu Pygame")

# Boucle principale pour garder la fenêtre ouverte
jeu = True
while jeu:
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            jeu = False

pygame.quit()