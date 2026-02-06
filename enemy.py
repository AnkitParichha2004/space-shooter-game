import pygame
import random
from settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, level):
        super().__init__()
        img = pygame.image.load("assets/enemy.png").convert_alpha()
        self.image = pygame.transform.smoothscale(img, (60, 60))
        self.rect = self.image.get_rect(
            x=random.randint(0, WIDTH-60),
            y=random.randint(-200, -50)
        )
        self.speed = random.randint(2, 5) + level


    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()
