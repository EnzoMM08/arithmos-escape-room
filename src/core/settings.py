
WIDTH = 1280
HEIGHT = 720
FPS = 60
TITLE = "ARITHMOS — Aventura Matemática"

# Paleta de cores
INK = (20, 25, 39)
PANEL = (31, 40, 58)
PANEL_LIGHT = (46, 58, 78)
CREAM = (246, 239, 218)
GOLD = (229, 181, 82)
GREEN = (104, 190, 126)
RED = (216, 91, 91)
BLUE = (107, 166, 220)
MUTED = (177, 187, 199)

# Configuração de cada fase
LEVEL_CONFIG = {
    1: {
        "name": "Floresta Encantada",
        "topic": "Princípio Fundamental da Contagem",
        "questions": 4,
        "required_correct": 2,
        "time_limit": 60
    },

    2: {
        "name": "Biblioteca Antiga",
        "topic": "Permutação",
        "questions": 5,
        "required_correct": 3,
        "time_limit": 55
    },

    3: {
        "name": "Montanhas Cristalinas",
        "topic": "Arranjo Simples",
        "questions": 8,
        "required_correct": 5,
        "time_limit": 50
    },

    4: {
        "name": "Ruínas Mágicas",
        "topic": "Combinação Simples",
        "questions": 10,
        "required_correct": 7,
        "time_limit": 45
    },

    5: {
        "name": "Castelo de Malakor",
        "topic": "Desafios Integrados",
        "questions": 12,
        "required_correct": 10,
        "time_limit": 40
    }
}

# Mantido para compatibilidade com outros arquivos
LEVEL_NAMES = {
    level: (config["name"], config["topic"])
    for level, config in LEVEL_CONFIG.items()
}
