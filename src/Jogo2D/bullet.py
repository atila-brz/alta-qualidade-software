from __future__ import annotations

import pygame

from settings import Settings
from ship import Ship


class Bullet(pygame.sprite.Sprite):
    """Gerencia os projeteis disparados pela nave."""

    def __init__(self, screen: pygame.Surface, settings: Settings, ship: Ship) -> None:
        super().__init__()
        self.screen = screen
        self.settings = settings

        self.rect: pygame.Rect = pygame.Rect(
            0, 0, settings.bullet_width, settings.bullet_height
        )
        self.rect.midtop = ship.rect.midtop
        self.y = float(self.rect.y)

    def update(self) -> None:
        self.y -= self.settings.bullet_speed
        self.rect.y = int(self.y)

    def draw_bullet(self) -> None:
        pygame.draw.rect(self.screen, self.settings.bullet_color, self.rect)
