import sys
import pygame

try:
    from src.Jogo2D.interfaces import BulletShooterProtocol, ShipMovementProtocol
except ModuleNotFoundError:
    from interfaces import BulletShooterProtocol, ShipMovementProtocol


class GameEventHandler:
    """Responsavel apenas por ler e tratar os eventos do teclado/janela."""

    def __init__(
        self, ship: ShipMovementProtocol, bullet_manager: BulletShooterProtocol
    ) -> None:
        self.ship = ship
        self.bullet_manager = bullet_manager

    def _check_events(self) -> None:
        """Responde a eventos de pressionamento de teclas e mouse (fechamento da janela)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event)
            elif event.type == pygame.KEYUP:
                self._handle_keyup(event)

    def _handle_keydown(self, event: pygame.event.Event) -> None:
        """Responde a eventos de pressionamento de teclas."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self.bullet_manager._fire_bullet()

    def _handle_keyup(self, event: pygame.event.Event) -> None:
        """Responde a eventos de soltura de teclas."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
