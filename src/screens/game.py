
import math
import pygame
from pathlib import Path

from src.core.settings import (
    WIDTH, HEIGHT, INK, PANEL, PANEL_LIGHT, CREAM, GOLD,
    GREEN, RED, BLUE, MUTED, LEVEL_CONFIG
)


class Game:
    def __init__(self, screen, questions, combat, audio):
        self.screen = screen
        self.questions = questions
        self.combat = combat
        self.audio = audio

        self.audio.play_music()

        # Caminho das fontes
        BASE_DIR = Path(__file__).resolve().parents[2]
        FONT_DIR = BASE_DIR / "assets" / "fonts"

        # Fonte decorativa para títulos
        self.title_font = pygame.font.Font(
            FONT_DIR / "CinzelDecorative-Bold.ttf",
            58
        )

        # Fonte principal
        self.font = pygame.font.Font(
            FONT_DIR / "Cinzel-Regular.ttf",
            28
        )

        self.small = pygame.font.Font(
            FONT_DIR / "Cinzel-Regular.ttf",
            20
        )

        self.medium = pygame.font.Font(
            FONT_DIR / "Cinzel-Regular.ttf",
            34
        )

        self.large = pygame.font.Font(
            FONT_DIR / "CinzelDecorative-Bold.ttf",
            48
        )

        self.state = "menu"
        self.level = 1

        self.correct = 0
        self.wrong = 0

        self.feedback = None
        self.explanation = ""
        self.selected = None

        self.background_time = 0.0
        self.player_flash = 0.0

        # Controle de tempo
        self.time_limit = 60
        self.time_left = 60.0

        # Alternativas reposicionadas dentro do painel
        self.answer_rects = [
            pygame.Rect(430, 370, 350, 55),
            pygame.Rect(800, 370, 350, 55),
            pygame.Rect(430, 435, 350, 55),
            pygame.Rect(800, 435, 350, 55),
        ]

        # Carregar sprite do jogador
        BASE_DIR = Path(__file__).resolve().parents[2]
        player_path = BASE_DIR / "assets" / "images" / "player.png"

        self.player_image = pygame.image.load(
            player_path
        ).convert_alpha()

        # Carregar sprite do inimigo
        enemy_path = BASE_DIR / "assets" / "images" / "enemy.png"

        self.enemy_image = pygame.image.load(
            enemy_path
        ).convert_alpha()

    # --------------------------------------------------
    # INICIALIZAÇÃO DE FASE
    # --------------------------------------------------

    def start_level(self, level):
        self.level = level

        config = LEVEL_CONFIG[self.level]

        self.combat.set_level_time(config["time_limit"])

        self.questions.load_level(
            level,
            amount=config["questions"]
        )

        self.correct = 0
        self.wrong = 0

        self.feedback = None
        self.selected = None
        self.explanation = ""

        self.time_limit = config["time_limit"]
        self.time_left = float(self.time_limit)

        self.combat.reset_for_level()

        self.state = "playing"

    # --------------------------------------------------
    # EVENTOS
    # --------------------------------------------------

    def handle_event(self, event):

        
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                if self.state == "playing":
                    self.state = "paused"

                elif self.state == "paused":
                    self.state = "playing"

            elif event.key == pygame.K_r and self.state in (
                "paused",
                "game_over"
            ):
                self.start_level(self.level)

            elif event.key == pygame.K_m and self.state in (
                "paused",
                "game_over"
            ):
                self.state = "menu"

            elif event.key == pygame.K_RETURN:

                if self.state == "feedback":
                    self._continue_after_feedback()

                elif self.state == "level_won":
                    self.start_level(self.level + 1)

                elif self.state in ("game_over", "campaign_won"):
                    self.state = "menu"


        
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if self.state == "menu":

                if pygame.Rect(470, 470, 340, 70).collidepoint(event.pos):
                    self.start_level(1)
                    self.audio.play("click")

            elif self.state == "playing":

                for index, rect in enumerate(self.answer_rects):
                    if rect.collidepoint(event.pos):
                        self._answer(index)
                        break

            elif self.state == "paused":

                if pygame.Rect(430, 390, 420, 55).collidepoint(event.pos):
                    self.state = "playing"
                    self.audio.play("click")

                elif pygame.Rect(430, 460, 420, 55).collidepoint(event.pos):
                    self.start_level(self.level)
                    self.audio.play("click")

                elif pygame.Rect(430, 530, 420, 55).collidepoint(event.pos):
                    self.state = "menu"
                    self.audio.play("click")

            elif self.state == "game_over":

                if pygame.Rect(430, 430, 420, 55).collidepoint(event.pos):
                    self.start_level(self.level)
                    self.audio.play("click")

                elif pygame.Rect(430, 510, 420, 55).collidepoint(event.pos):
                    self.state = "menu"
                    self.audio.play("click")

            elif self.state == "level_won":

                if pygame.Rect(430, 500, 420, 65).collidepoint(event.pos):
                    self.start_level(self.level + 1)
                    self.audio.play("click")

            elif self.state == "campaign_won":

                if pygame.Rect(430, 500, 420, 65).collidepoint(event.pos):
                    self.state = "menu"
                    self.audio.play("click")


    # --------------------------------------------------
    # RESPOSTAS
    # --------------------------------------------------

    def _answer(self, selected_index):

        if self.state != "playing":
            return

        question = self.questions.current()

        if question is None:
            return

        self.selected = selected_index

        if selected_index == -1:
            # Tempo esgotado
            self.wrong += 1
            self.feedback = "timeout"

        elif self.questions.answer_is_correct(selected_index):
            self.correct += 1
            self.feedback = "correct"

            self.combat.defeat_enemy()
            self.audio.play("correct")

        else:
            self.wrong += 1
            self.feedback = "wrong"

            self.audio.play("wrong")

        self.explanation = question["resolucao"]

        if self.feedback == "timeout":
            self.audio.play("wrong")

        self.state = "feedback"

    # --------------------------------------------------
    # PROGRESSÃO
    # --------------------------------------------------

    def _continue_after_feedback(self):

        self.questions.next()

        self.feedback = None
        self.selected = None

        if self.questions.finished:

            required = LEVEL_CONFIG[self.level]["required_correct"]

            if self.correct >= required:

                if self.level == 5:
                    self.state = "campaign_won"

                else:
                    self.state = "level_won"

                self.audio.play("victory")

            else:
                self.state = "game_over"

                self.message = (
                    f"Você acertou {self.correct}/{self.questions.total}. "
                    f"São necessários {required} acertos. "
                    "Tente novamente!"
                )

            return

        # Reinicia o cronômetro para a próxima questão
        self.time_left = float(self.time_limit)

        self.state = "playing"

    # --------------------------------------------------
    # ATUALIZAÇÃO
    # --------------------------------------------------

    def update(self, dt):

        self.background_time += dt

        if self.player_flash > 0:
            self.player_flash = max(
                0,
                self.player_flash - dt
            )

        if self.state == "playing":

            # Contagem regressiva
            self.time_left = max(
                0,
                self.time_left - dt
            )

            # Tempo esgotado: conta como erro
            if self.time_left <= 0:
                self._answer(-1)
                return

            took_hit = self.combat.update(dt)

            if took_hit:
                self.player_flash = 0.35
                self.audio.play("hit")

                if not self.combat.player_is_alive:
                    self.state = "game_over"

                    self.message = (
                        "As criaturas alcançaram você. "
                        "Tente novamente!"
                    )

    # --------------------------------------------------
    # DESENHO PRINCIPAL
    # --------------------------------------------------

    def draw(self):

        self._draw_background()

        if self.state == "menu":
            self._draw_menu()

        elif self.state in ("playing", "feedback", "paused"):

            self._draw_battle()

            if self.state == "feedback":
                self._draw_feedback()

            elif self.state == "paused":
                self._draw_pause_menu()

        elif self.state == "level_won":

            self._draw_result(
                "FASE CONCLUÍDA!",
                f"{self.correct}/{self.questions.total} acertos — próxima região desbloqueada.",
                "ENTER ou clique para continuar"
            )

        elif self.state == "game_over":

            self._draw_game_over()

        elif self.state == "campaign_won":

            self._draw_result(
                "ARITHMOS FOI SALVO!",
                "Você derrotou Malakor e restaurou a magia do mundo!",
                "ENTER ou clique para voltar ao menu"
            )

    # --------------------------------------------------
    # CENÁRIO
    # --------------------------------------------------

    def _draw_background(self):

        # ==========================================
        # 1. CÉU NOTURNO COM DEGRADÊ
        # ==========================================

        for y in range(HEIGHT):
            t = y / HEIGHT

            r = int(9 + 13 * t)
            g = int(13 + 17 * t)
            b = int(31 + 24 * t)

            pygame.draw.line(
                self.screen,
                (r, g, b),
                (0, y),
                (WIDTH, y)
            )

        # ==========================================
        # 2. LUA E BRILHO
        # ==========================================

        moon_glow = pygame.Surface(
            (WIDTH, HEIGHT),
            pygame.SRCALPHA
        )

        for radius, alpha in [
            (115, 5),
            (90, 8),
            (65, 12)
        ]:
            pygame.draw.circle(
                moon_glow,
                (170, 190, 230, alpha),
                (1030, 125),
                radius
            )

        self.screen.blit(moon_glow, (0, 0))

        pygame.draw.circle(
            self.screen,
            (225, 228, 211),
            (1030, 125),
            43
        )

        pygame.draw.circle(
            self.screen,
            (195, 204, 197),
            (1018, 112),
            7
        )

        pygame.draw.circle(
            self.screen,
            (195, 204, 197),
            (1045, 139),
            5
        )

        # ==========================================
        # 3. ESTRELAS
        # ==========================================

        for i in range(95):

            x = (i * 173 + 37) % WIDTH
            y = (i * 79 + 19) % 300

            brightness = 130 + (i * 17) % 120
            radius = 1 + (i % 3 == 0)

            pygame.draw.circle(
                self.screen,
                (brightness, brightness, min(255, brightness + 15)),
                (x, y),
                radius
            )

        # Algumas estrelas brilhantes
        for x, y in [(180, 90), (390, 145), (770, 75), (1150, 220)]:

            pygame.draw.line(
                self.screen,
                (180, 195, 225),
                (x - 5, y),
                (x + 5, y),
                2
            )

            pygame.draw.line(
                self.screen,
                (180, 195, 225),
                (x, y - 5),
                (x, y + 5),
                2
            )

        # ==========================================
        # 4. MONTANHAS DISTANTES
        # ==========================================

        pygame.draw.polygon(
            self.screen,
            (22, 34, 54),
            [
                (0, 390),
                (180, 245),
                (330, 370),
                (520, 225),
                (720, 375),
                (930, 250),
                (1120, 365),
                (1280, 270),
                (1280, 600),
                (0, 600)
            ]
        )

        # ==========================================
        # 5. FUNÇÃO PARA DESENHAR PINHEIROS
        # ==========================================

        def draw_pine(x, base_y, height, color, trunk_color):

            width = height * 0.55

            # Tronco
            pygame.draw.rect(
                self.screen,
                trunk_color,
                (
                    int(x - width * 0.07),
                    int(base_y - height * 0.22),
                    int(width * 0.14),
                    int(height * 0.22)
                )
            )

            # Copas em camadas
            for layer in range(3):

                top = base_y - height + layer * height * 0.24
                spread = width * (0.30 + layer * 0.20)

                pygame.draw.polygon(
                    self.screen,
                    color,
                    [
                        (int(x), int(top)),
                        (int(x - spread), int(top + height * 0.36)),
                        (int(x + spread), int(top + height * 0.36))
                    ]
                )

        # ==========================================
        # 6. FLORESTA DISTANTE
        # ==========================================

        distant_trees = [
            (30, 420, 190),
            (180, 400, 155),
            (350, 415, 180),
            (530, 390, 170),
            (700, 410, 190),
            (890, 400, 160),
            (1080, 420, 185),
            (1240, 400, 200)
        ]

        for x, y, h in distant_trees:

            draw_pine(
                x,
                y,
                h,
                (19, 48, 55),
                (27, 36, 38)
            )

        # ==========================================
        # 7. FLORESTA INTERMEDIÁRIA
        # ==========================================

        middle_trees = [
            (-20, 530, 260),
            (140, 510, 220),
            (310, 535, 250),
            (500, 510, 230),
            (720, 535, 250),
            (930, 515, 230),
            (1110, 535, 260),
            (1290, 520, 280)
        ]

        for x, y, h in middle_trees:

            draw_pine(
                x,
                y,
                h,
                (12, 36, 38),
                (23, 31, 31)
            )

        # ==========================================
        # 8. CHÃO DA FLORESTA
        # ==========================================

        pygame.draw.rect(
            self.screen,
            (17, 35, 32),
            (0, 500, WIDTH, 220)
        )

        pygame.draw.ellipse(
            self.screen,
            (28, 48, 39),
            (-100, 510, 800, 260)
        )

        pygame.draw.ellipse(
            self.screen,
            (24, 43, 36),
            (570, 515, 850, 250)
        )

        # ==========================================
        # 9. CAMINHO DE TERRA
        # ==========================================

        pygame.draw.polygon(
            self.screen,
            (49, 46, 43),
            [
                (470, 720),
                (820, 720),
                (700, 520),
                (590, 520)
            ]
        )

        pygame.draw.polygon(
            self.screen,
            (62, 55, 46),
            [
                (520, 720),
                (770, 720),
                (690, 530),
                (610, 530)
            ]
        )

        # Pedras no caminho
        for x, y, radius in [
            (560, 620, 5),
            (700, 680, 7),
            (640, 575, 4),
            (750, 600, 5),
            (590, 690, 4)
        ]:

            pygame.draw.ellipse(
                self.screen,
                (92, 87, 76),
                (x, y, radius * 2, radius)
            )

        # ==========================================
        # 10. VEGETAÇÃO E GRAMA
        # ==========================================

        for i in range(100):

            x = (i * 113 + 23) % WIDTH
            y = 530 + (i * 47) % 180

            if 480 < x < 810:
                continue

            pygame.draw.line(
                self.screen,
                (35, 75, 48),
                (x, y),
                (x - 4, y - 9),
                2
            )

            pygame.draw.line(
                self.screen,
                (49, 91, 55),
                (x, y),
                (x + 4, y - 7),
                2
            )

        # ==========================================
        # 11. COGUMELOS MÁGICOS
        # ==========================================

        for x, y in [(110, 640), (1030, 660), (1160, 570), (270, 580)]:

            pygame.draw.rect(
                self.screen,
                (210, 190, 160),
                (x - 3, y, 6, 12)
            )

            pygame.draw.ellipse(
                self.screen,
                (145, 65, 100),
                (x - 11, y - 7, 22, 12)
            )

            pygame.draw.circle(
                self.screen,
                (235, 205, 190),
                (x - 4, y - 2),
                2
            )

            pygame.draw.circle(
                self.screen,
                (235, 205, 190),
                (x + 5, y - 3),
                2
            )

        # ==========================================
        # 12. LUZES MÁGICAS
        # ==========================================

        for i in range(28):

            x = (i * 157 + 51) % WIDTH
            y = 400 + (i * 67) % 230

            pulse = abs(math.sin(self.background_time * 2 + i))

            radius = 2 + int(pulse * 2)

            pygame.draw.circle(
                self.screen,
                (95, 205, 165),
                (x, y),
                radius
            )

            pygame.draw.circle(
                self.screen,
                (180, 245, 190),
                (x, y),
                1
            )

        # ==========================================
        # 13. ÁRVORES EM PRIMEIRO PLANO
        # ==========================================

        for x in [-25, 1305]:

            pygame.draw.rect(
                self.screen,
                (16, 27, 27),
                (x, 0, 55, HEIGHT)
            )

            for branch_y in [90, 210, 340, 470]:

                pygame.draw.polygon(
                    self.screen,
                    (12, 30, 29),
                    [
                        (x - 45, branch_y + 75),
                        (x + 25, branch_y),
                        (x + 100, branch_y + 75)
                    ]
                )

    # --------------------------------------------------
    # MENU
    # --------------------------------------------------

    def _draw_menu(self):

        self._text(
            "ARITHMOS",
            self.title_font,
            GOLD,
            (WIDTH // 2, 205),
            center=True
        )

        self._text(
            "Aventura matemática",
            self.medium,
            CREAM,
            (WIDTH // 2, 265),
            center=True
        )

        self._text(
            "Resolva os enigmas. Derrote as criaturas. Salve o reino.",
            self.font,
            MUTED,
            (WIDTH // 2, 330),
            center=True
        )

        pygame.draw.rect(
            self.screen,
            PANEL,
            (470, 470, 340, 70),
            border_radius=16
        )

        pygame.draw.rect(
            self.screen,
            GOLD,
            (470, 470, 340, 70),
            3,
            border_radius=16
        )

        self._text(
            "INICIAR AVENTURA",
            self.medium,
            CREAM,
            (640, 505),
            center=True
        )

        self._draw_hero(125, 555, scale=0.85)
        self._draw_enemy(1120, 555, scale=0.8)

    # --------------------------------------------------
    # INTERFACE DA BATALHA
    # --------------------------------------------------

    def _draw_battle(self):

        config = LEVEL_CONFIG[self.level]

        # Cabeçalho
        pygame.draw.rect(
            self.screen,
            PANEL,
            (24, 20, 1232, 74),
            border_radius=14
        )

        self._text(
            f"FASE {self.level}/5  •  {config['name']}",
            self.medium,
            GOLD,
            (48, 34)
        )

        self._text(
            config["topic"],
            self.small,
            CREAM,
            (50, 67)
        )


        # Vida do jogador
        self._text(
            "VIDA",
            self.small,
            CREAM,
            (1030, 32)
        )

        for i in range(self.combat.player_hp_max):

            color = (
                RED
                if i < self.combat.player_hp
                else (75, 75, 82)
            )

            pygame.draw.circle(
                self.screen,
                color,
                (1100 + i * 42, 47),
                13
            )

        question = self.questions.current()

        if question is None:
            return

        # Personagens
        self._draw_hero(170, 450, scale=1.0)

        self._draw_enemy(
            int(self.combat.enemy_x),
            450,
            scale=1.0
        )

        # Painel da questão
        pygame.draw.rect(
            self.screen,
            PANEL,
            (28, 145, 1224, 385),
            border_radius=18
        )

        pygame.draw.rect(
            self.screen,
            (91, 107, 123),
            (28, 145, 1224, 385),
            2,
            border_radius=18
        )

        progress = self.questions.index + 1
        total = self.questions.total
        required = config["required_correct"]

        self._text(
            f"QUESTÃO {progress}/{total}     ACERTOS: {self.correct}/{required}",
            self.small,
            GOLD,
            (55, 162)
        )

        self._text(
            question["topico"],
            self.small,
            MUTED,
            (55, 190)
        )

        self._draw_wrapped(
            question["narrativa"],
            self.small,
            GOLD,
            55,
            218,
            1160,
            24,
            max_lines=2
        )

        self._draw_wrapped(
            question["enunciado"],
            self.font,
            CREAM,
            55,
            265,
            1160,
            29,
            max_lines=3
        )

        # Alternativas: todas dentro do painel
        for i, rect in enumerate(self.answer_rects):

            hovered = rect.collidepoint(
                pygame.mouse.get_pos()
            )

            color = (
                PANEL_LIGHT
                if hovered
                else (39, 51, 69)
            )

            pygame.draw.rect(
                self.screen,
                color,
                rect,
                border_radius=10
            )

            pygame.draw.rect(
                self.screen,
                (101, 121, 139),
                rect,
                2,
                border_radius=10
            )

            label = (
                f"{'ABCD'[i]})  "
                f"{question['alternativas'][i]}"
            )

            self._draw_wrapped(
                label,
                self.small,
                CREAM,
                rect.x + 14,
                rect.y + 8,
                rect.width - 28,
                20,
                max_lines=2
            )

        # Área inferior
        self._text(
            "Responda antes que a criatura alcance você!",
            self.small,
            MUTED,
            (WIDTH // 2, 610),
            center=True
        )

        self._draw_enemy_progress()

    # --------------------------------------------------
    # DISTÂNCIA DA CRIATURA
    # --------------------------------------------------

    
    
    
    def _draw_enemy_progress(self):

        bar_x = 420
        bar_y = 645
        bar_width = 440
        bar_height = 14

        # Progresso da aproximação:
        # 0 = inimigo distante
        # 1 = inimigo chegou ao jogador
        progress = max(
            0.0,
            min(1.0, self.combat.enemy_progress)
        )

        # Distância restante
        remaining = 1.0 - progress

        # Fundo da barra
        pygame.draw.rect(
            self.screen,
            (50, 53, 62),
            (bar_x, bar_y, bar_width, bar_height),
            border_radius=7
        )

        # Barra vermelha: começa cheia e diminui da direita para a esquerda
        remaining_width = int(bar_width * remaining)

        if remaining_width > 0:

            pygame.draw.rect(
                self.screen,
                RED,
                (bar_x, bar_y, remaining_width, bar_height),
                border_radius=7
            )

        # Miniatura do jogador: posição fixa à esquerda
        player_icon = pygame.transform.smoothscale(
            self.player_image,
            (42, 42)
        )

        player_rect = player_icon.get_rect(
            center=(bar_x - 35, bar_y + 7)
        )

        self.screen.blit(player_icon, player_rect)

        # Miniatura do inimigo: direita -> esquerda
        enemy_icon = pygame.transform.smoothscale(
            self.enemy_image,
            (42, 42)
        )

        enemy_x = bar_x + int(bar_width * remaining)

        enemy_rect = enemy_icon.get_rect(
            center=(enemy_x, bar_y + 7)
        )

        self.screen.blit(enemy_icon, enemy_rect)

        # Legenda
        self._text(
            "DISTÂNCIA DA CRIATURA",
            self.small,
            MUTED,
            (640, 675),
            center=True
        )




    # --------------------------------------------------
    # FEEDBACK
    # --------------------------------------------------

    def _draw_feedback(self):

        question = self.questions.round_questions[
            self.questions.index
        ]

        color = (
            GREEN
            if self.feedback == "correct"
            else RED
        )

        if self.feedback == "correct":
            title = "ACERTOU! Ataque mágico!"

        elif self.feedback == "timeout":
            title = "TEMPO ESGOTADO!"

        else:
            title = "NÃO FOI DESSA VEZ!"

        pygame.draw.rect(
            self.screen,
            (13, 20, 31),
            (150, 215, 980, 300),
            border_radius=20
        )

        pygame.draw.rect(
            self.screen,
            color,
            (150, 215, 980, 300),
            3,
            border_radius=20
        )

        self._text(
            title,
            self.large,
            color,
            (640, 255),
            center=True
        )

        self._draw_wrapped(
            self.explanation,
            self.font,
            CREAM,
            205,
            330,
            870,
            32,
            max_lines=3
        )

        self._text(
            "Pressione ENTER para continuar",
            self.small,
            GOLD,
            (640, 465),
            center=True
        )

    # --------------------------------------------------
    # PERSONAGEM PRINCIPAL
    # --------------------------------------------------

    def _draw_hero(self, x, y, scale=1.0):

        # Movimento suave de flutuação
        float_offset = math.sin(self.background_time * 4.0) * 2.5

        # Tamanho do personagem
        original_width, original_height = self.player_image.get_size()

        new_height = int(180 * scale)
        new_width = int(
            original_width * new_height / original_height
        )

        player = pygame.transform.scale(
            self.player_image,
            (new_width, new_height)
        )

        # Sombra no chão
        shadow_width = int(90 * scale)
        shadow_height = int(20 * scale)

        shadow = pygame.Surface(
            (shadow_width + 20, shadow_height + 20),
            pygame.SRCALPHA
        )

        pygame.draw.ellipse(
            shadow,
            (0, 0, 0, 75),
            (10, 5, shadow_width, shadow_height)
        )

        shadow_rect = shadow.get_rect(
            center=(int(x), int(y + 42 * scale))
        )

        self.screen.blit(shadow, shadow_rect)

        # Posicionamento do personagem
        player_rect = player.get_rect(
            midbottom=(
                int(x),
                int(y + 35 * scale + float_offset)
            )
        )

        # Efeito de dano
        if self.player_flash > 0:
            player.set_alpha(130)

        self.screen.blit(player, player_rect)

    # --------------------------------------------------
    # INIMIGO
    # --------------------------------------------------

    
    def _draw_enemy(self, x, y, scale=1.0):

        # Movimento suave de flutuação
        float_offset = math.sin(self.background_time * 5.0) * 3.0

        # Preservar proporção original do sprite
        original_width, original_height = self.enemy_image.get_size()

        new_height = int(180 * scale)
        new_width = int(
            original_width * new_height / original_height
        )

        enemy = pygame.transform.scale(
            self.enemy_image,
            (new_width, new_height)
        )

        # Sombra no chão
        shadow_width = int(100 * scale)
        shadow_height = int(20 * scale)

        shadow = pygame.Surface(
            (shadow_width + 20, shadow_height + 20),
            pygame.SRCALPHA
        )

        pygame.draw.ellipse(
            shadow,
            (0, 0, 0, 85),
            (10, 5, shadow_width, shadow_height)
        )

        shadow_rect = shadow.get_rect(
            center=(int(x), int(y + 42 * scale))
        )

        self.screen.blit(shadow, shadow_rect)

        # Posicionamento do inimigo
        enemy_rect = enemy.get_rect(
            midbottom=(
                int(x),
                int(y + 35 * scale + float_offset)
            )
        )

        self.screen.blit(enemy, enemy_rect)


    # --------------------------------------------------
    # TELAS DE RESULTADO
    # --------------------------------------------------

    def _draw_overlay(self, title, subtitle):

        pygame.draw.rect(
            self.screen,
            (8, 12, 20),
            (250, 250, 780, 190),
            border_radius=20
        )

        self._text(
            title,
            self.large,
            GOLD,
            (640, 300),
            center=True
        )

        self._text(
            subtitle,
            self.font,
            CREAM,
            (640, 370),
            center=True
        )

    
    def _draw_pause_menu(self):

        pygame.draw.rect(
            self.screen,
            (8, 12, 20),
            (250, 150, 780, 460),
            border_radius=20
        )

        self._text(
            "JOGO PAUSADO",
            self.large,
            GOLD,
            (640, 235),
            center=True
        )

        buttons = [
            (430, 390, "CONTINUAR"),
            (430, 460, "REINICIAR FASE"),
            (430, 530, "VOLTAR AO MENU")
        ]

        for x, y, label in buttons:

            rect = pygame.Rect(x, y, 420, 55)

            pygame.draw.rect(
                self.screen,
                PANEL_LIGHT,
                rect,
                border_radius=12
            )

            pygame.draw.rect(
                self.screen,
                GOLD,
                rect,
                2,
                border_radius=12
            )

            self._text(
                label,
                self.small,
                CREAM,
                rect.center,
                center=True
            )


    def _draw_game_over(self):

        pygame.draw.rect(
            self.screen,
            (13, 20, 31),
            (190, 140, 900, 470),
            border_radius=24
        )

        pygame.draw.rect(
            self.screen,
            RED,
            (190, 140, 900, 470),
            3,
            border_radius=24
        )

        self._text(
            "FIM DE JOGO",
            self.large,
            RED,
            (640, 220),
            center=True
        )

        self._draw_wrapped(
            self.message or "Você foi derrotado!",
            self.font,
            CREAM,
            270,
            300,
            740,
            32,
            max_lines=3
        )

        buttons = [
            (430, 430, "TENTAR NOVAMENTE"),
            (430, 510, "VOLTAR AO MENU")
        ]

        for x, y, label in buttons:

            rect = pygame.Rect(x, y, 420, 55)

            pygame.draw.rect(
                self.screen,
                PANEL_LIGHT,
                rect,
                border_radius=12
            )

            pygame.draw.rect(
                self.screen,
                GOLD,
                rect,
                2,
                border_radius=12
            )

            self._text(
                label,
                self.small,
                CREAM,
                rect.center,
                center=True
            )



    def _draw_result(self, title, subtitle, hint):

        pygame.draw.rect(
            self.screen,
            (13, 20, 31),
            (190, 200, 900, 370),
            border_radius=24
        )

        pygame.draw.rect(
            self.screen,
            GOLD,
            (190, 200, 900, 370),
            3,
            border_radius=24
        )

        self._text(
            title,
            self.large,
            GOLD,
            (640, 275),
            center=True
        )

        self._draw_wrapped(
            subtitle,
            self.font,
            CREAM,
            270,
            355,
            740,
            32,
            max_lines=3
        )

        pygame.draw.rect(
            self.screen,
            PANEL_LIGHT,
            (430, 500, 420, 65),
            border_radius=12
        )

        self._text(
            hint,
            self.small,
            CREAM,
            (640, 523),
            center=True
        )

    # --------------------------------------------------
    # FUNÇÕES AUXILIARES
    # --------------------------------------------------

    def _text(self, text, font, color, position, center=False):

        surface = font.render(str(text), True, color)
        rect = surface.get_rect()

        if center:
            rect.center = position
        else:
            rect.topleft = position

        self.screen.blit(surface, rect)

    def _draw_wrapped(
        self,
        text,
        font,
        color,
        x,
        y,
        max_width,
        line_height,
        max_lines=4
    ):

        words = str(text).split()

        lines = []
        current = ""

        for word in words:

            candidate = f"{current} {word}".strip()

            if font.size(candidate)[0] <= max_width:
                current = candidate

            else:

                if current:
                    lines.append(current)

                current = word

        if current:
            lines.append(current)

        for i, line in enumerate(lines[:max_lines]):

            self._text(
                line,
                font,
                color,
                (x, y + i * line_height)
            )
