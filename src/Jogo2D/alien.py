from __future__ import annotations

import pygame

from settings import Settings


class Alien(pygame.sprite.Sprite):
    """Um alienigena individual da frota."""

    def __init__(self, screen: pygame.Surface, settings: Settings) -> None:
        super().__init__()
        self.screen = screen
        self.settings = settings

        self.image = pygame.Surface((50, 40))
        self.image.fill(self.settings.alien_color)
        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self) -> None:
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = int(self.x)

    def check_edges(self) -> bool:
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0
