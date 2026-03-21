class Settings:
    """Armazena todas as configuracoes do jogo."""

    def __init__(self) -> None:
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        self.ship_speed = 1.5
        self.ship_color = (30, 30, 30)

        self.bullet_speed = 2.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullet_allowed = 3

        self.alien_speed = 0.4
        self.alien_color = (0, 200, 70)
        self.fleet_drop_speed = 10
        self.fleet_direction = 1
