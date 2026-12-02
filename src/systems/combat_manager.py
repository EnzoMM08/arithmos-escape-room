
class CombatManager:
    """Controla a aproximação dos inimigos e o dano ao jogador."""

    def __init__(self):
        self.player_hp_max = 3
        self.player_hp = self.player_hp_max

        self.enemy_start_x = 1110.0
        self.enemy_x = self.enemy_start_x

        self.enemy_speed = 34.0
        self.invulnerability = 0.0

        self.time_limit = 60.0
        self.time_remaining = self.time_limit

    def set_level_time(self, seconds):
        self.time_limit = float(seconds)
        self.time_remaining = self.time_limit

    def update(self, dt, combat_active=True):
        if not combat_active:
            return False

        if self.invulnerability > 0:
            self.invulnerability = max(
                0,
                self.invulnerability - dt
            )

        # A barra diminui continuamente.
        self.time_remaining = max(
            0.0,
            self.time_remaining - dt
        )

        # O inimigo alcança o jogador.
        if self.time_remaining <= 0:
            if self.invulnerability <= 0:
                self.player_hp -= 1
                self.invulnerability = 1.0

                # Reinicia a aproximação após o ataque.
                self.reset_enemy()
                return True

        # Movimento visual do inimigo proporcional ao tempo.
        progress = 1.0 - (
            self.time_remaining / self.time_limit
        )

        self.enemy_x = (
            self.enemy_start_x
            - progress * (self.enemy_start_x - 250)
        )

        return False

    def reset_enemy(self):
        self.time_remaining = self.time_limit
        self.enemy_x = self.enemy_start_x

    def defeat_enemy(self):
        self.reset_enemy()

    def reset_for_level(self):
        self.player_hp = self.player_hp_max
        self.invulnerability = 0.0
        self.reset_enemy()

    @property
    def player_is_alive(self):
        return self.player_hp > 0

    @property
    def enemy_progress(self):
        if self.time_limit <= 0:
            return 1.0

        return max(
            0.0,
            min(
                1.0,
                1.0 - self.time_remaining / self.time_limit
            )
        )
