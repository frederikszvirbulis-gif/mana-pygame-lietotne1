import pygame
import random

pygame.init()

# Loga iestatījumi
PLATUMS = 800
AUGSTUMS = 600
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Kosmoss - Savāc zvaigznes!")

# Krāsas
FONS = (10, 10, 40)
ZILS = (0, 150, 255)
DZELTENS = (255, 230, 0)
SARKANS = (255, 50, 50)
BALTS = (255, 255, 255)

# Spēles iestatījumi
speletajs = pygame.Rect(375, 500, 50, 50)
moneta = pygame.Rect(
    random.randint(0, 760), 100, 30, 30
)
skerslis = pygame.Rect(300, 300, 150, 25)

ATRUMS = 6
punkti = 0

fonts = pygame.font.SysFont("Arial", 30)
liels_fonts = pygame.font.SysFont("Arial", 55)

pulkstenis = pygame.time.Clock()
darbojas = True

while darbojas:
    pulkstenis.tick(60)

    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # Spēlētāja vadība
    taustini = pygame.key.get_pressed()

    if taustini[pygame.K_LEFT] and speletajs.left > 0:
        speletajs.x -= ATRUMS

    if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS

    if taustini[pygame.K_UP] and speletajs.top > 0:
        speletajs.y -= ATRUMS

    if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
        speletajs.y += ATRUMS

    # Monētas savākšana
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.x = random.randint(0, 770)
        moneta.y = random.randint(50, 550)

    # Bīstamais šķērslis
    if speletajs.colliderect(skerslis):
        punkti = max(0, punkti - 1)
        speletajs.x = 375
        speletajs.y = 500

    # Fons
    ekrans.fill(FONS)

    # Zvaigznes fonā
    for i in range(30):
        x = (i * 97) % PLATUMS
        y = (i * 53) % AUGSTUMS
        pygame.draw.circle(ekrans, BALTS, (x, y), 2)

    # Objekti
    pygame.draw.rect(ekrans, ZILS, speletajs)
    pygame.draw.circle(
        ekrans, DZELTENS, moneta.center, 15
    )
    pygame.draw.rect(ekrans, SARKANS, skerslis)

    # Punkti
    teksti = fonts.render(
        f"Punkti: {punkti}", True, BALTS
    )
    ekrans.blit(teksti, (10, 10))

    # Norāde lietotājam
    norade = fonts.render(
        "Vadiba: bultinas | Merkis: 10 p.", True, BALTS
    )
    ekrans.blit(norade, (350, 10))

    # Uzvaras nosacījums
    if punkti >= 10:
        uzvara = liels_fonts.render(
            "TU UZVAREJI!", True, DZELTENS
        )
        taisnsturis = uzvara.get_rect(
            center=(PLATUMS // 2, AUGSTUMS // 2)
        )
        ekrans.blit(uzvara, taisnsturis)

    pygame.display.update()

pygame.quit()