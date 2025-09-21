import pygame
import sys

pygame.init()

# Screen
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Hello, Game!")

# Posisi bola
x, y = 200, 150
radius = 30
speed = 5

# Loop utama
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Cek tombol ditekan
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed

    # Gambar ulang
    screen.fill((0, 0, 0))  # background hitam
    pygame.draw.circle(screen, (255, 0, 0), (x, y), radius)  # bola merah
    pygame.display.flip()
