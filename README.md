# 🏰 Escape Room RPG: A Masmorra de Arithmos

Jogo digital educativo no estilo **Escape Room RPG** desenvolvido em Python, voltado para a prática de **Análise Combinatória** do Ensino Médio. Preso nas profundezas da Masmorra de Arithmos, o jogador deve atravessar cinco câmaras com dificuldade progressiva, decifrar enigmas matemáticos e derrotar o chefão final, **Arquimago Malakor**, acumulando **12 acertos** para conquistar a liberdade.

---

## 🎯 Estrutura das Fases e Conteúdos

O jogo é dividido em 5 salas temáticas, cobrindo os principais tópicos da Análise Combinatória com aumento gradual de complexidade interpretativa e restrições:

| Fase | Câmara | Nível | Acertos Exigidos | Questões no Banco | Conteúdos Abordados |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **1** | Câmara do Portão Rúnico | Fácil | 2 | 14 | Princípio Fundamental da Contagem (PFC) |
| **2** | Biblioteca dos Anagramas | Básico | 3 | 14 | Permutação Simples e com Repetição |
| **3** | Galeria dos Espelhos | Intermediário | 5 | 13 | Arranjo Simples |
| **4** | Santuário das Runas | Avançado | 7 | 13 | Combinação Simples |
| **5** | Trono do Arquimago Malakor | Difícil | 10 | 13 | Problemas com Restrições e Integração de Conceitos |
| **Total** | — | — | **27** | **67** | — |

---

## ⚙️ Mecânicas e Regras do Jogo

* **Sorteio Aleatório sem Repetição:** A cada partida, as questões de cada fase são embaralhadas, garantindo que nenhum desafio se repita enquanto houver questões inéditas no banco daquela sala.
* **Sistema de Combate e Vida (HP):** Cada erro aciona armadilhas ou ataques inimigos, reduzindo os pontos de vida do jogador. Ao errar, uma nova questão do mesmo nível é apresentada **sem perda dos acertos já conquistados na fase**.
* **Batalha Final contra o Chefão:** Na Fase 5, o jogador enfrenta o Arquimago Malakor protegido por 4 escudos arcanos. Cada resposta correta quebra um escudo, culminando no golpe final na 12ª questão acertada.
* **Ciclo Completo de Partida:** Conta com telas de início, transições entre câmaras, indicadores visuais de progresso, efeitos sonoros, trilha de fundo, condições de vitória/derrota (por esgotamento de vidas ou tempo) e opção de reiniciar uma nova partida.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Pygame-CE** (interface gráfica, renderização de fontes, eventos e sistema de áudio)
* **JSON** (estruturação do banco de questões, gabaritos e resoluções)

---

## 📂 Estrutura do Repositório

```text
arithmos-escape-room/
├── assets/
│   ├── audio/                   # Trilha sonora (math_game_music.wav) e efeitos (correct.wav)
│   ├── fonts/                   # Tipografias Cinzel e Cinzel Decorative (.ttf)
│   └── images/                  # Sprites do jogador (player.png) e do inimigo (enemy.png)
├── data/
│   └── questions.json           # Banco completo com 67 questões verificadas e resolvidas
├── src/
│   ├── core/
│   │   ├── __init__.py
│   │   └── settings.py          # Configurações globais (resolução, cores, FPS e constantes)
│   ├── screens/
│   │   ├── __init__.py
│   │   └── game.py              # Telas do jogo (início, gameplay, transição, vitória e derrota)
│   ├── systems/
│   │   ├── __init__.py
│   │   ├── audio_manager.py     # Gerenciamento de trilha sonora e efeitos sonoros
│   │   ├── combat_manager.py    # Lógica de combate, vidas (HP) e escudos do chefão
│   │   └── question_manager.py  # Sorteio sem repetição, validação e avanço de fases
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── animations.py        # Utilitários de animações e transições visuais
│   │   └── assets.py            # Utilitários de carregamento de recursos gráficos
│   └── __init__.py
├── main.py                      # Ponto de entrada e loop principal do jogo
├── requirements.txt             # Dependências do projeto
└── README.md                    # Documentação do projeto
```

---

## 🚀 Como Executar Localmente

### 1. Pré-requisitos
Certifique-se de ter o **Python 3.10 ou superior** instalado em sua máquina.

### 2. Clonar o repositório
```bash
git clone [https://github.com/EnzoMM08/arithmos-escape-room.git](https://github.com/EnzoMM08/arithmos-escape-room.git)
cd arithmos-escape-room
```

### 3. Criar e ativar o ambiente virtual
* **Windows (PowerShell ou CMD):**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
* **Linux / macOS:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 4. Instalar as dependências e iniciar o jogo
```bash
pip install -r requirements.txt
python main.py
```

---

## 📚 Banco de Questões

Todas as **67 questões** estão armazenadas em `data/questions.json` (codificação UTF-8). Cada registro contém:
* `id` e `topico` matemático correspondente;
* `narrativa` contextualizada à sala da masmorra;
* `enunciado` e 4 `alternativas`;
* `correta` (índice da resposta certa) e `resolucao` matemática detalhada passo a passo.
