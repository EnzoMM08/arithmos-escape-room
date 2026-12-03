
from pathlib import Path
import pygame


class AudioManager:
    """Áudio opcional: o jogo funciona sem arquivos de som."""

    def __init__(self, audio_dir):
        self.audio_dir = Path(audio_dir)
        self.sounds = {}

        self.music_path = self.audio_dir / "math_game_music.wav"

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()

            for name in (
                "correct",
                "wrong",
                "hit",
                "victory",
                "click"
            ):
                path = self.audio_dir / f"{name}.wav"

                if path.exists():
                    self.sounds[name] = pygame.mixer.Sound(str(path))

        except pygame.error:
            self.sounds = {}

    def play(self, name):
        sound = self.sounds.get(name)

        if sound:
            sound.play()

    def play_music(self):
        if self.music_path.exists() and pygame.mixer.get_init():
            try:
                pygame.mixer.music.load(str(self.music_path))
                pygame.mixer.music.set_volume(0.35)
                pygame.mixer.music.play(-1)

            except pygame.error:
                pass

    def stop_music(self):
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
