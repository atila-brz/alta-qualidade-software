import pygame
from src.Jogo2D.ship import Ship
from src.Jogo2D.settings import Settings


def test_ship_move_direita():
    pygame.init()

    screen = pygame.display.set_mode((800, 600))
    settings = Settings()

    ship = Ship(screen, settings)

    x_inicial = ship.x

    ship.moving_right = True
    ship.update()

    assert ship.x > x_inicial
