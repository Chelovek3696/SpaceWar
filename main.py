import pygame, sys, texts
from settings import FPS, HEIGHT, WIDTH
from game import Game

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(texts.WINDOW_TITLE)
clock = pygame.time.Clock()
game = Game()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        game.handle_events(event)
    if not running:
        break


    keys = pygame.key.get_pressed()
    game.update(keys)
    game.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()