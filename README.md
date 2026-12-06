# 🏰 ARITHMOS — Escape Room RPG de Análise Combinatória

Jogo digital educativo no estilo **Escape Room RPG** desenvolvido em Python e Pygame, voltado para a prática de **Análise Combinatória** do Ensino Médio. O jogador atravessa cinco regiões temáticas com dificuldade progressiva, enfrentando criaturas e decifrando enigmas matemáticos até derrotar o chefão final, **Malakor**.

---

## 🎯 Estrutura das Fases e Conteúdos

O jogo é dividido em 5 fases temáticas com cenários animados próprios, cobrindo os principais tópicos da Análise Combinatória:

| Fase | Cenário | Conteúdo Matemático | Acertos Exigidos | Questões na Rodada | Tempo por Questão | Banco Total |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **1** | Floresta Encantada | Princípio Fundamental da Contagem | 2 | 4 | 60s | 14 |
| **2** | Biblioteca Antiga | Permutação Simples e com Repetição | 3 | 5 | 55s | 14 |
| **3** | Montanhas Cristalinas | Arranjo Simples | 5 | 8 | 50s | 13 |
| **4** | Ruínas Mágicas | Combinação Simples | 7 | 10 | 45s | 13 |
| **5** | Castelo de Malakor | Desafios Integrados e Restrições | 10 | 12 | 40s | 13 |
| **Total** | — | — | **27** | **39** | — | **67** |

---

## ⚙️ Mecânicas e Controles

* **Sorteio Aleatório sem Repetição:** A cada fase, as questões são sorteadas aleatoriamente do banco sem repetição durante a rodada.
* **Sistema de Tempo e Vida (HP):** O jogador possui **3 pontos de vida**. Enquanto pensa na resposta, o inimigo avança; se o tempo esgotar, o inimigo ataca e reduz 1 ponto de vida.
* **Feedback com Resolução:** Após cada resposta (correta, incorreta ou tempo esgotado), o jogo exibe a resolução matemática passo a passo da questão.
* **Batalha Final:** Na Fase 5, o jogador enfrenta o chefão **Malakor** no Castelo.
* **Atalhos de Teclado e Mouse:**
  * **Clique com o mouse:** Seleciona alternativas e navega pelos botões.
  * **`ENTER`:** Avança após o feedback ou telas de conclusão.
  * **`ESC`:** Pausa ou retoma a partida.
  * **`R`:** Reinicia a fase atual (nas telas de pausa ou fim de jogo).
  * **`M`:** Retorna ao menu principal (nas telas de pausa ou fim de jogo).

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Pygame / Pygame-CE** (renderização gráfica, cenários procedurais animados, fontes e sistema de áudio)
* **JSON** (estruturação do banco de questões, gabaritos e resoluções)

---

## 📂 Estrutura do Repositório

```text
arithmos-escape-room/
├── assets/
│   ├── audio/                   # Trilha sonora (math_game_music.wav) e efeitos (click, correct, hit, victory, wrong)
│   ├── fonts/                   # Tipografias Cinzel e Cinzel Decorative (.ttf)
│   └── images/                  # Sprites do jogador (player.png), inimigo (enemy.png) e chefão (malakor.png)
├── data/
│   └── questions.json           # Banco completo com 67 questões verificadas e resolvidas
├── docs/
│   └── Banco de Questoes.md     # Documento formatado com enunciados, gabaritos e resoluções
├── src/
│   ├── core/
│   │   ├── __init__.py
│   │   └── settings.py          # Configurações globais (resolução, paleta de cores, FPS e regras das fases)
│   ├── screens/
│   │   ├── __init__.py
│   │   └── game.py              # Cenários animados, HUD, combate, feedback e telas do jogo
│   ├── systems/
│   │   ├── __init__.py
│   │   ├── audio_manager.py     # Gerenciamento de música de fundo e efeitos sonoros
│   │   ├── combat_manager.py    # Lógica de aproximação do inimigo, tempo e vida (HP)
│   │   └── question_manager.py  # Validação do JSON, sorteio sem repetição e verificação de respostas
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── animations.py
│   │   └── assets.py
│   └── __init__.py
├── main.py                      # Ponto de entrada e loop principal do jogo
├── requirements.txt             # Dependências do projeto
└── README.md                    # Documentação do projeto
```

---

## 🚀 Como Executar no VS Code

1. **Abra a pasta do projeto** (`arithmos-escape-room`) no **VS Code**.
2. **Abra o terminal integrado** do VS Code (`Ctrl + '` ou menu **Terminal > New Terminal**).
3. **Crie e ative o ambiente virtual (`venv`):**
   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   * **Windows (PowerShell ou CMD):**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
4. **Instale o Pygame e as dependências do `requirements.txt`:**
   ```bash
   pip install pygame-ce
   pip install -r requirements.txt
   ```
5. **Inicie o jogo:**
   ```bash
   python main.py
   ```

---

## 📚 Banco de Questões

Todas as **67 questões** estão armazenadas em `data/questions.json` (codificação UTF-8) e documentadas em `docs/Banco de Questoes.md`. Cada registro contém:
* `id` e `topico` matemático correspondente;
* `narrativa` contextualizada à aventura;
* `enunciado` e 4 `alternativas`;
* `correta` (índice de `0` a `3` da resposta certa) e `resolucao` matemática passo a passo.
