import random

from Meteoriti.Object.game_object import GameObject
from Meteoriti.settings import WIDTH, METEOR_SPEED


class Meteor(GameObject):
    def __init__(self, image):
        super().__init__(image)
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.bottom = 0
        self.speed = METEOR_SPEED

    def update(self):
        self.rect.y += self.speed