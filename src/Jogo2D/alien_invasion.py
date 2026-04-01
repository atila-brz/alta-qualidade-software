import pygame
from typing import Type

from settings import Settings
from ship import Ship
from bullet_manager import BulletManager
from fleet_manager import FleetManager
from game_events import GameEventHandler
from game_renderer import GameRenderer
from fast_alien import FastAlien
from interfaces import (
    BulletManagerProtocol,
    FleetManagerProtocol,
    GameEventHandlerProtocol,
    GameRendererProtocol,
)


class AlienInvasion:
    """Gerencia o jogo e seus comportamentos."""

    def __init__(
        self,
        bullet_manager_cls: type[BulletManagerProtocol] = BulletManager,
        fleet_manager_cls: type[FleetManagerProtocol] = FleetManager,
        event_handler_cls: type[GameEventHandlerProtocol] = GameEventHandler,
        renderer_cls: type[GameRendererProtocol] = GameRenderer,
        alien_class: type = FastAlien,
    ) -> None:
        """Construtor da classe que inicializa o jogo e cria os recursos básicos"""
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self.screen, self.settings)

        self.bg_color = self.settings.bg_color

        self.bullet_manager: BulletManagerProtocol = bullet_manager_cls(
            self.screen, self.settings, self.ship
        )
        self.fleet_manager: FleetManagerProtocol = fleet_manager_cls(
            self.screen, self.settings, self.ship, alien_class
        )
        self.event_handler: GameEventHandlerProtocol = event_handler_cls(
            self.ship, self.bullet_manager
        )
        self.renderer: GameRendererProtocol = renderer_cls(
            self.screen,
            self.bg_color,
            self.ship,
            self.bullet_manager.bullets,
            self.fleet_manager.aliens,
        )

    def _update_game_state(self) -> None:
        """Atualiza a posição da nave, dos projéteis e dos alienígenas."""
        self.ship.update()
        self.bullet_manager._update_bullets(self.fleet_manager.aliens)
        self.fleet_manager._update_aliens()

    def run_game(self) -> None:
        """Cria um laço de repetição para a tela sempre ficar visível até que o usuário decida fechar a janela."""
        self.fleet_manager.create_fleet()
        while True:
            self.event_handler._check_events()
            self._update_game_state()
            self.renderer._render_screen()


if __name__ == "__main__":
    alien_invasion = AlienInvasion()
    alien_invasion.run_game()
