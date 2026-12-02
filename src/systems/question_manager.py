
import json
import random
from pathlib import Path


class QuestionManager:
    """Carrega e valida o JSON; sorteia questões sem repetição na rodada."""

    REQUIRED_FIELDS = {
        "id",
        "topico",
        "narrativa",
        "enunciado",
        "alternativas",
        "correta",
        "resolucao"
    }

    def __init__(self, database_path):
        self.database_path = Path(database_path)

        if not self.database_path.exists():
            raise FileNotFoundError(
                f"Banco não encontrado: {self.database_path}\n"
                "Confirme se data/questions.json existe."
            )

        if self.database_path.stat().st_size == 0:
            raise ValueError(
                f"O arquivo {self.database_path} está vazio. "
                "Cole nele o conteúdo JSON do banco de questões."
            )

        try:
            with self.database_path.open("r", encoding="utf-8-sig") as file:
                self.database = json.load(file)

        except json.JSONDecodeError as exc:
            raise ValueError(
                f"JSON inválido em {self.database_path}, "
                f"linha {exc.lineno}, coluna {exc.colno}: {exc.msg}"
            ) from exc

        self._validate_database()

        self.round_questions = []
        self.index = 0

    def _validate_database(self):
        if not isinstance(self.database, dict):
            raise ValueError(
                "A raiz do JSON deve ser um objeto com fase_1 ... fase_5."
            )

        for level in range(1, 6):
            key = f"fase_{level}"
            questions = self.database.get(key)

            if not isinstance(questions, list):
                raise ValueError(
                    f"'{key}' não existe ou não contém uma lista."
                )

            if len(questions) < 10:
                raise ValueError(
                    f"{key} possui {len(questions)} questões; "
                    "são necessárias pelo menos 10."
                )

            for pos, question in enumerate(questions, start=1):
                missing = self.REQUIRED_FIELDS - set(question)

                if missing:
                    raise ValueError(
                        f"Questão {pos} de {key} sem os campos: "
                        f"{', '.join(sorted(missing))}"
                    )

                if len(question["alternativas"]) != 4:
                    raise ValueError(
                        f"Questão {question['id']} precisa ter 4 alternativas."
                    )

                correct = question["correta"]

                if not isinstance(correct, int) or not 0 <= correct < 4:
                    raise ValueError(
                        f"Questão {question['id']}: "
                        "'correta' deve ser um índice de 0 a 3."
                    )

    def load_level(self, level, amount=10):
        key = f"fase_{level}"
        available = self.database[key]

        if amount > len(available):
            raise ValueError(
                f"{key} não possui {amount} questões."
            )

        self.round_questions = random.sample(available, amount)
        self.index = 0

    def current(self):
        if self.index >= len(self.round_questions):
            return None

        return self.round_questions[self.index]

    def answer_is_correct(self, selected_index):
        question = self.current()

        return (
            question is not None
            and selected_index == question["correta"]
        )

    def next(self):
        self.index += 1

    @property
    def finished(self):
        return self.index >= len(self.round_questions)

    @property
    def total(self):
        return len(self.round_questions)
