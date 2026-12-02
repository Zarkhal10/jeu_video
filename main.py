import random
import pygame
import os 
from perso import Perso
from decor import Endroit
from projectile import Projectile
from moustique import Mechant_moustique


ma_map = Endroit(1500, 1200)
perso = ma_map.perso
moustique = Mechant_moustique(200, 150)
# BARRE DE VIE
def dessiner_barre_de_vie(surface, x, y, vie, vie_max):
    if vie_max <= 0:
        return
    vie = max(0, min(vie, vie_max))
    largeur_barre = 200
    hauteur_barre = 25

    pourcentage = vie / vie_max
    largeur_verte = int(largeur_barre * pourcentage)

    if pourcentage > 0.5:
        couleur = (0, 255, 0)
    elif pourcentage > 0.2:
        couleur = (255, 165, 0)
    else:
        couleur = (255, 0, 0)

    # Fond
    pygame.draw.rect(surface,(50, 0, 0),(x, y, largeur_barre, hauteur_barre))

    # Vie restante
    pygame.draw.rect(surface,couleur,(x, y, largeur_verte, hauteur_barre))

    # Bordure
    pygame.draw.rect(surface,(0, 0, 0),(x, y, largeur_barre, hauteur_barre),2)

camera_x=0
camera_y=0

en_cours = True
horloge = pygame.time.Clock()

while en_cours:


    for event in pygame.event.get():
        touches = pygame.key.get_pressed()
        if event.type == pygame.QUIT:
            en_cours = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                ma_map.perso.launch_projectile()

            if event.key == pygame.K_e and perso.mana >= 10 :
                # Mesurer les manas tant que la barre de mana n'est pas la
                print("| Mana :", perso.mana)
    # Le sort air marche pas jsp pourquoi
                if touches[pygame.K_UP] :
                    perso.lancer_projectile_air()
                elif touches[pygame.K_DOWN] and perso.au_sol :
                    perso.bouclier_eau()
                elif touches[pygame.K_DOWN] and not perso.au_sol:
                    perso.lancer_projectile_roche()
                else :
                    perso.lancer_projectile_feu()

# Faire sauter le perso
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                perso.commencer_saut()


    # Déplacer le personnage
    ma_map.perso.deplacer(
        touches,
        ma_map.largeur,
        ma_map.hauteur
    )

    #Faire sauter le personnage
    perso.actualiser_saut(ma_map.hauteur - perso.longueur)
    
    # Pas de limite avec calcul de posit° cam
    perso=ma_map.perso
    largeur_ecran = ma_map.fenetre.get_width()
    hauteur_ecran = ma_map.fenetre.get_height()
    camera_x=perso.x + perso.taille//2-largeur_ecran//2
    camera_y=perso.y + perso.taille//2-hauteur_ecran//2

    # Effacer l'écran
    ma_map.fenetre.fill((0,0,0))
    ma_map.fenetre.blit(ma_map.decor, (-camera_x, -camera_y))

    # Dessiner le personnage
    ma_map.perso.dessiner(ma_map.fenetre, camera_x, camera_y)

    # Déplacer le moustique
    moustique.deplacer()

    # Dessiner le moustique
    moustique.afficher(ma_map.fenetre)

    # Dessiner la barre de vie du moustique
    moustique.update_barre_de_vie(ma_map.fenetre)

    # Dessiner barre de vie du perso
    dessiner_barre_de_vie(
        ma_map.fenetre,
        20,
        20,
        perso.vie,
        perso.vie_max
    )

    #Pour retirer des PDV a mon moustiques quand il se prend un projectile
    for projectile in list(ma_map.perso.all_projectile):
        rect_moustique = pygame.Rect(moustique.x, moustique.y, moustique.image.get_width(), moustique.image.get_height())
        if projectile.rect.colliderect(rect_moustique):
            moustique.health -= 20
            ma_map.perso.all_projectile.remove(projectile)

    #Appliquer l'ensemble des images de mon groupe de projectile
    for projectile in ma_map.perso.all_projectile:
        projectile.move()
        ma_map.perso.all_projectile.draw(ma_map.fenetre)

    #Projctile élèments 
    for projectile in list(perso.tous_les_projectiles):
        projectile.move()

    perso.tous_les_projectiles.draw(ma_map.fenetre)

    # Actualiser
    pygame.display.flip()

    #Limiter à 60 FPS
    horloge.tick(60)


pygame.quit()