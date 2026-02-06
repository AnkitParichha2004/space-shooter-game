import pygame

class Explosion(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.frames = []
        for i in range(1, 6):
            img = pygame.image.load(
                f"assets/explosions/explosion{i}.png"
            ).convert_alpha()
            img = pygame.transform.smoothscale(img, (80, 80))
            self.frames.append(img)

        self.index = 0
        self.image = self.frames[self.index]
        self.rect = self.image.get_rect(center=(x, y))
        self.animation_speed = 0.3

    def update(self):
        self.index += self.animation_speed
        if self.index >= len(self.frames):
            self.kill()
        else:
            self.image = self.frames[int(self.index)]
