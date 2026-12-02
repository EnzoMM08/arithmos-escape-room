# 🏰 Escape Room RPG: A Masmorra de Arithmos

Jogo digital educativo no estilo **Escape Room RPG** desenvolvido em Python, voltado para a prática de **Análise Combinatória** do Ensino Médio. Preso nas profundezas da Masmorra de Arithmos, o jogador deve atravessar cinco câmaras com dificuldade progressiva, decifrar enigmas matemáticos e derrotar o chefão final, **Arquimago Malakor**, acumulando **12 acertos** para conquistar a liberdade.

---

## 🎯 Estrutura das Fases e Conteúdos

O jogo é dividido em 5 salas temáticas, cobrindo os principais tópicos da Análise Combinatória com aumento gradual de complexidade interpretativa e restrições:

| Fase | Câmara | Nível | Acertos Exigidos | Questões no Banco | Conteúdos Abordados |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **1** | Câmara do Portão Rúnico | Fácil | 1 | 14 | Princípio Fundamental da Contagem (PFC) |
| **2** | Biblioteca dos Anagramas | Básico | 2 | 14 | Permutação Simples e com Repetição |
| **3** | Galeria dos Espelhos | Intermediário | 2 | 13 | Arranjo Simples |
| **4** | Santuário das Runas | Avançado | 3 | 13 | Combinação Simples |
| **5** | Trono do Arquimago Malakor | Difícil | 4 | 13 | Problemas com Restrições e Integração de Conceitos |
| **Total** | — | — | **12** | **67** | — |

---

## ⚙️ Mecânicas e Regras do Jogo

* **Sorteio Aleatório sem Repetição:** A cada partida, as questões de cada fase são embaralhadas, garantindo que nenhum desafio se repita enquanto houver questões inéditas no banco daquela sala.
* **Sistema de Combate e Vida (HP):** Cada erro aciona armadilhas ou ataques inimigos, reduzindo os pontos de vida do jogador. Ao errar, uma nova questão do mesmo nível é apresentada **sem perda dos acertos já conquistados na fase**.
* **Batalha Final contra o Chefão:** Na Fase 5, o jogador enfrenta o Arquimago Malakor protegido por 4 escudos arcanos. Cada resposta correta quebra um escudo, culminando no golpe final na 12ª questão acertada.
* **Ciclo Completo de Partida:** Conta com telas de início, transições entre câmaras, indicadores visuais de progresso, efeitos sonoros, trilha de fundo, condições de vitória/derrota (por esgotamento de vidas ou tempo) e opção de reiniciar uma nova partida.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Pygame-CE** (interface gráfica, animações, eventos e sistema de áudio)
* **JSON** (estruturação do banco de questões, gabaritos e resoluções)

---

## 📂 Estrutura do Repositório

```text
escape-room-combinatoria/
├── assets/
│   ├── fonts/             # Tipografias utilizadas na interface
│   ├── images/            # Cenários das salas, personagens e sprites do chefão
│   └── sounds/            # Trilha sonora e efeitos de acerto, dano e vitória
├── data/
│   └── questoes.json      # Banco completo com 67 questões verificadas e resolvidas
├── docs/
│   └── banco_questoes.md  # Documento de apoio com enunciados, respostas e resoluções
├── src/
│   ├── engine.py          # Lógica das fases, sorteio sem repetição, vidas e pontuação
│   └── ui.py              # Componentes visuais, caixas de diálogo e barras de status
├── main.py                # Ponto de entrada e loop principal do jogo
├── requirements.txt       # Dependências do projeto
└── README.md
```

---

## 🚀 Como Executar Localmente

### 1. Pré-requisitos
Certifique-se de ter o **Python 3.10 ou superior** instalado em sua máquina.

### 2. Clonar o repositório
```bash
git clone [https://github.com/enzomakihara/escape-room-combinatoria.git](https://github.com/enzomakihara/escape-room-combinatoria.git)
cd escape-room-combinatoria
```

### 3. Criar e ativar o ambiente virtual
* **Linux / macOS:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```
* **Windows (PowerShell ou CMD):**
  ```bash
  python -m venv .venv
  .venv\Scripts\activate
  ```

### 4. Instalar as dependências e iniciar o jogo
```bash
pip install -r requirements.txt
python main.py
```

---

## 📚 Banco de Questões

Todas as **67 questões** estão armazenadas em `data/questoes.json` (codificação UTF-8) e documentadas na pasta `docs/`. Cada registro contém:
* `id` e `topico` matemático correspondente;
* `narrativa` contextualizada à sala da masmorra;
* `enunciado` e 4 `alternativas`;
* `correta` (índice da resposta certa) e `resolucao` matemática detalhada passo a passo.
