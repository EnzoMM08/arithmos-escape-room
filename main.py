
from pathlib import Path
import pygame
import json

from src.core.settings import WIDTH, HEIGHT, FPS, TITLE
from src.systems.question_manager import QuestionManager
from src.systems.combat_manager import CombatManager
from src.systems.audio_manager import AudioManager
from src.screens.game import Game


def main():
    pygame.init()
    pygame.display.set_caption(TITLE)

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    project_root = Path(__file__).resolve().parent
    database = project_root / "data" / "questions.json"

    try:
        questions = QuestionManager(database)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Não foi possível carregar o banco de questões: {exc}")
        pygame.quit()
        return

    combat = CombatManager()
    audio = AudioManager(project_root / "assets" / "audio")

    game = Game(screen, questions, combat, audio)

    running = True

    while running:
        dt = min(clock.tick(FPS) / 1000.0, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                game.handle_event(event)

        game.update(dt)
        game.draw()

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
