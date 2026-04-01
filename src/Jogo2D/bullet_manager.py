import pygame
from bullet import Bullet
from settings import Settings

from interfaces import ShipPositionProtocol


class BulletManager:
    """Responsavel apenas por criar, atualizar e desenhar os projeteis."""

    def __init__(
        self, screen: pygame.Surface, settings: Settings, ship: ShipPositionProtocol
    ) -> None:
        self.screen = screen
        self.settings = settings
        self.ship = ship
        self.bullets = pygame.sprite.Group()

    def _fire_bullet(self) -> None:
        """Dispara um projetil se o limite de projeteis ainda nao tiver sido alcancado."""
        if len(self.bullets) < self.settings.bullet_allowed:
            new_bullet = Bullet(self.screen, self.settings, self.ship)
            self.bullets.add(new_bullet)

    def _update_bullets(self, aliens) -> None:
        """Atualiza a posicao dos projeteis e se livra dos projeteis antigos."""
        self.bullets.update()
        self._remove_offscreen_bullets()
        self._check_bullet_alien_collisions(aliens)

    def _remove_offscreen_bullets(self) -> None:
        """Remove os projeteis que desapareceram da tela."""
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def _check_bullet_alien_collisions(self, aliens) -> None:
        """Verifica colisoes entre projeteis e alienigenas."""
        pygame.sprite.groupcollide(self.bullets, aliens, True, True)
