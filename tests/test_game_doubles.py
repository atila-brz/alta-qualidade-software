from unittest.mock import Mock

import pygame

from src.Jogo2D.game_events import GameEventHandler


class StubShip:
    def __init__(self):
        self.moving_right = False
        self.moving_left = False


class StubBulletManager:
    def __init__(self):
        self.fire_calls = 0

    def _fire_bullet(self) -> None:
        self.fire_calls += 1


def test_game_event_handler_com_stub(monkeypatch):
    ship = StubShip()
    bullet_manager = StubBulletManager()
    handler = GameEventHandler(ship, bullet_manager)

    events = [pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_RIGHT})]
    monkeypatch.setattr(pygame.event, "get", lambda: events)

    handler._check_events()

    assert ship.moving_right is True


def test_game_event_handler_com_mock(monkeypatch):
    ship = StubShip()
    bullet_manager = Mock()
    handler = GameEventHandler(ship, bullet_manager)

    events = [pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})]
    monkeypatch.setattr(pygame.event, "get", lambda: events)

    handler._check_events()

    bullet_manager._fire_bullet.assert_called_once()
