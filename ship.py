from pathlib import Path
import pygame
from settings import Settings


class Ship():
    def __init__(self, ai_game):

        self.settings = ai_game.settings

        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        

        self.image = pygame.image.load(str(Path(__file__).parent / 'images' / 'ship2.png'))

        self.image = pygame.transform.scale(self.image, (self.settings.ship_width, self.settings.ship_height))


        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom


        self.x = float(self.rect.x)
        self.moving_right = False
        self.moving_left = False

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.x = max(0, min(self.x, self.screen_rect.width - self.rect.width))
        self.rect.x = int(self.x)

    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)