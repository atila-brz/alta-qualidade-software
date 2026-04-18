from __future__ import annotations

from typing import cast

import pygame

try:
    from src.Jogo2D.settings import Settings
except ModuleNotFoundError:
    from settings import Settings


class Ship(pygame.sprite.Sprite):
    """Gerencia a nave controlada pelo jogador."""

    def __init__(self, screen: pygame.Surface, settings: Settings) -> None:
        super().__init__()
        self.screen = screen
        self.settings = settings

        self.rect: pygame.Rect = pygame.Rect(0, 0, 60, 48)
        screen_rect = cast(pygame.Rect | pygame.FRect, screen.get_rect())
        self.rect.midbottom = screen_rect.midbottom
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def update(self) -> None:
        screen_rect = cast(pygame.Rect | pygame.FRect, self.screen.get_rect())
        if self.moving_right and self.rect.right < screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = int(self.x)

    def blitme(self) -> None:
        pygame.draw.rect(self.screen, self.settings.ship_color, self.rect)
