from __future__ import annotations

from typing import Protocol

import pygame


class ShipMovementProtocol(Protocol):
    moving_right: bool
    moving_left: bool


class ShipPositionProtocol(Protocol):
    rect: pygame.Rect | pygame.FRect


class ShipRenderableProtocol(Protocol):
    def blitme(self) -> None: ...


class BulletShooterProtocol(Protocol):
    def _fire_bullet(self) -> None: ...


class BulletManagerProtocol(BulletShooterProtocol, Protocol):
    bullets: pygame.sprite.Group

    def _update_bullets(self, aliens: pygame.sprite.Group) -> None: ...


class FleetManagerProtocol(Protocol):
    aliens: pygame.sprite.Group

    def create_fleet(self) -> None: ...
    def _update_aliens(self) -> None: ...


class GameEventHandlerProtocol(Protocol):
    def _check_events(self) -> None: ...


class GameRendererProtocol(Protocol):
    def _render_screen(self) -> None: ...
