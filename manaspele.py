import pygame

pygame.init()

print("Pygame installed successfully!")


import pygame
import random
import sys

pygame.init()

# Ekrana iestatijumi
WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Izvairies no blokiem!")

clock = pygame.time.Clock()

# Krāsas
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Speletaja iestatijumi
player = pygame.Rect(275, 500, 50, 50)
player_speed = 7

# Bloki
blocks = []
block_speed = 5

# Punkti
score = 0
font = pygame.font.SysFont(None, 40)

game_over = False

# Galvenais cikls
while True:

    clock.tick(60)

    # Notikumi
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if not game_over:

        # Speletaja kustiba
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += player_speed

        if keys[pygame.K_UP] and player.top > 0:
            player.y -= player_speed

        if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
            player.y += player_speed

        # Jauna bloka izveide
        if random.randint(1, 25) == 1:
            x = random.randint(0, WIDTH - 40)
            block = pygame.Rect(x, -40, 40, 40)
            blocks.append(block)

        # Bloku kustiba
        for block in blocks:
            block.y += block_speed

            # Sadursme
            if player.colliderect(block):
                game_over = True

        # Nonem blokus, kas izkritusi no ekrana
        for block in blocks[:]:
            if block.top > HEIGHT:
                blocks.remove(block)
                score += 1

        # Grutaka spele
        if score > 10:
            block_speed = 7

        if score > 20:
            block_speed = 9

    # Zimet ekranu
    screen.fill(WHITE)

    # Speletajs
    pygame.draw.rect(screen, BLUE, player)

    # Bloki
    for block in blocks:
        pygame.draw.rect(screen, RED, block)

    # Punktu attelosana
    score_text = font.render(
        "Punkti: " + str(score), True, BLACK
    )
    screen.blit(score_text, (10, 10))

    # Game Over
    if game_over:

        over_text = font.render(
            "SPĒLE BEIDZĀS!", True, RED
        )

        restart_text = font.render(
            "Aizver logu, lai izietu", True, BLACK
        )

        screen.blit(over_text, (180, 250))
        screen.blit(restart_text, (130, 300))

    pygame.display.update()
    
