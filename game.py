import pygame

from Meteoriti.Object.meteor import Meteor
from Meteoriti.settings import METEOR_INTERVAL, HEIGHT, WIDTH
from Object.player import Player
from assets import load_image
from settings import PLAYER_SIZE, METEOR_SIZE
from texts import  GAME_OVER_TEXT, SCORE_LABEL

SPAWN_METEOR = pygame.USEREVENT + 1

class Game:
    def __init__(self):
        player_image = load_image('assets/player.png', PLAYER_SIZE)
        self.meteor_image = load_image('assets/meteor.png', METEOR_SIZE)

        self.player = Player(player_image)
        self.meteors = []
        self.score = 0
        self.game_over = False
        self.font = pygame.font.SysFont('Comic sans', 36)

        pygame.time.set_timer(SPAWN_METEOR, METEOR_INTERVAL)

    def handle_events(self, event):
        if event.type == SPAWN_METEOR and not self.game_over:
            self.meteors.append(Meteor(self.meteor_image))

    def update(self, keys):
        if self.game_over:
            return

        self.player.move(keys)
        for meteor in self.meteors[:]:
            meteor.update()

            if self.player.rect.colliderect(meteor.rect):
                self.game_over = True
                pygame.time.set_timer(SPAWN_METEOR, 0)
                return

            if meteor.rect.top >= HEIGHT:
                self.meteors.remove(meteor)
                self.score += 1

    def draw(self, screen):
        screen.fill((15, 15, 30))
        self.player.draw(screen)
        for meteor in self.meteors[:]:
            meteor.draw(screen)
        score_image = self.font.render(f'{SCORE_LABEL}: {self.score}', True, (255, 255, 255))
        if self.game_over:
            message_image = self.font.render(GAME_OVER_TEXT, True, (255, 255, 255))
            message_rect = message_image.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(message_image)