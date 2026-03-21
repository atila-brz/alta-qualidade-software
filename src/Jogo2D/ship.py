from __future__ import annotations

import pygame

from settings import Settings


class Ship(pygame.sprite.Sprite):
    """Gerencia a nave controlada pelo jogador."""

    def __init__(self, screen: pygame.Surface, settings: Settings) -> None:
        super().__init__()
        self.screen = screen
        self.settings = settings

        self.rect = pygame.Rect(0, 0, 60, 48)
        self.rect.midbottom = screen.get_rect().midbottom
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def update(self) -> None:
        if self.moving_right and self.rect.right < self.screen.get_rect().right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = int(self.x)

    def blitme(self) -> None:
        pygame.draw.rect(self.screen, self.settings.ship_color, self.rect)
