import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Wiki Game")

font = pygame.font.SysFont(None, 36)

def draw_text(text, pos):
    text_surface = font.render(text, True, (255, 255, 255))
    screen.blit(text_surface, pos)

running = True
while running:
    screen.fill((0, 0, 0))  # Black background

    draw_text("Welcome to the Wiki Game!", (50, 50))
    draw_text("Press SPACE to start", (50, 100))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                print("Start game logic here")

    pygame.display.flip()

pygame.quit()
sys.exit()
