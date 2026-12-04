# 📚 Banco de Questões — Escape Room RPG: A Masmorra de Arithmos

Este documento reúne todas as **67 questões** de Análise Combinatória utilizadas no jogo, organizadas progressivamente nas **5 fases**, contendo contexto narrativo, enunciado, alternativas, gabarito oficial e resolução matemática detalhada.

---

## 🚪 Fase 1 — Câmara do Portão Rúnico (Nível: Fácil)
**Conteúdo:** Princípio Fundamental da Contagem (PFC) | **Meta na fase:** 1 acerto | **Total no banco:** 14 questões

### Questão 1 (`f1_01`)
* **Contexto:** Você desperta na primeira câmara da Masmorra de Arithmos. Diante de você há um portão de ferro com 3 anéis giratórios.
* **Enunciado:** O primeiro anel possui 4 símbolos diferentes, o segundo possui 3 símbolos e o terceiro possui 5 símbolos. De quantas maneiras distintas é possível alinhar um símbolo de cada anel para testar uma combinação?
* **Alternativas:**
  * A) 12
  * B) 45
  * **C) 60**
  * D) 120
* **Gabarito:** Alternativa **C**
* **Resolução:** Pelo Princípio Fundamental da Contagem (PFC), multiplicamos as opções de cada anel: $4 \times 3 \times 5 = 60$ maneiras distintas.

---

### Questão 2 (`f1_02`)
* **Contexto:** Antes de avançar pelo corredor escuro, você encontra um baú de suprimentos com equipamentos básicos de aventureiro.
* **Enunciado:** No baú há 3 espadas diferentes, 2 escudos distintos e 4 poções de tipos variados. Se você só pode carregar 1 espada, 1 escudo e 1 poção, de quantos modos diferentes pode montar seu kit?
* **Alternativas:**
  * **A) 24**
  * B) 9
  * C) 18
  * D) 36
* **Gabarito:** Alternativa **A**
* **Resolução:** Pelo Princípio Fundamental da Contagem, multiplicamos as possibilidades de escolha de cada item: $3 \times 2 \times 4 = 24$ modos.

---

### Questão 3 (`f1_03`)
* **Contexto:** Um mapa gravado na parede mostra os caminhos subterrâneos entre a Sala Inicial, o Salão dos Ecos e a Ponte de Pedra.
* **Enunciado:** Existem 4 túneis ligando a Sala Inicial ao Salão dos Ecos, e 3 passarelas ligando o Salão dos Ecos à Ponte de Pedra. De quantas maneiras diferentes você pode ir da Sala Inicial até a Ponte de Pedra passando pelo Salão dos Ecos?
* **Alternativas:**
  * A) 7
  * **B) 12**
  * C) 16
  * D) 24
* **Gabarito:** Alternativa **B**
* **Resolução:** Para cada um dos 4 túneis escolhidos na primeira etapa, há 3 opções de passarela na segunda. Pelo PFC: $4 \times 3 = 12$ trajetos.

---

### Questão 4 (`f1_04`)
* **Contexto:** Uma estátua de gárgula segura uma placa metálica onde deve ser digitado um código numérico de 3 algarismos.
* **Enunciado:** Quantos códigos numéricos de 3 algarismos podem ser formados utilizando apenas os dígitos 1, 2, 3, 4 e 5, sendo permitida a repetição de dígitos?
* **Alternativas:**
  * A) 15
  * B) 60
  * **C) 125**
  * D) 243
* **Gabarito:** Alternativa **C**
* **Resolução:** Como a repetição é permitida, temos 5 opções para cada uma das 3 posições do código: $5 \times 5 \times 5 = 125$ códigos.

---

### Questão 5 (`f1_05`)
* **Contexto:** Para atravessar um fosso com espinhos, você precisa acionar uma sequência de alavancas coloridas nas paredes.
* **Enunciado:** Na parede esquerda há 5 alavancas e na parede direita há 6 alavancas. Você deve puxar exatamente uma alavanca da esquerda e uma da direita. Quantas sequências diferentes podem ser feitas?
* **Alternativas:**
  * A) 11
  * B) 25
  * **C) 30**
  * D) 36
* **Gabarito:** Alternativa **C**
* **Resolução:** Pelo PFC, basta multiplicar as 5 opções da parede esquerda pelas 6 opções da parede direita: $5 \times 6 = 30$ sequências.

---

### Questão 6 (`f1_06`)
* **Contexto:** Um altar alquímico exige que você misture duas essências mágicas em um caldeirão para abrir a passagem secreta.
* **Enunciado:** Sobre a mesa existem 6 frascos de essência ígnea e 4 frascos de essência glacial. Escolhendo 1 frasco de cada tipo, quantas misturas diferentes podem ser preparadas?
* **Alternativas:**
  * A) 10
  * B) 20
  * **C) 24**
  * D) 48
* **Gabarito:** Alternativa **C**
* **Resolução:** Aplicando o Princípio Fundamental da Contagem: $6 \text{ opções de essência ígnea} \times 4 \text{ opções de essência glacial} = 24$ misturas.

---

### Questão 7 (`f1_07`)
* **Contexto:** O guardião espectral da primeira porta faz uma charada sobre moedas encantadas para liberar a passagem.
* **Enunciado:** Ao lançar 4 moedas mágicas distintas simultaneamente, quantos resultados diferentes (sequências de cara ou coroa) podem ocorrer?
* **Alternativas:**
  * A) 8
  * B) 12
  * **C) 16**
  * D) 32
* **Gabarito:** Alternativa **C**
* **Resolução:** Cada moeda possui 2 resultados possíveis (cara ou coroa). Para 4 moedas, temos $2 \times 2 \times 2 \times 2 = 2^4 = 16$ resultados.

---

### Questão 8 (`f1_08`)
* **Contexto:** Você encontra um cofre antigo cujo mecanismo exige uma senha formada por duas letras seguidas de um algarismo.
* **Enunciado:** Dispondo das vogais A, E, I, O, U para as letras e dos dígitos pares 2, 4, 6, 8 para o algarismo, quantas senhas distintas podem ser criadas podendo repetir letras?
* **Alternativas:**
  * A) 80
  * **B) 100**
  * C) 120
  * D) 125
* **Gabarito:** Alternativa **B**
* **Resolução:** São 5 opções para a 1ª letra, 5 para a 2ª letra (pois pode repetir) e 4 opções para o dígito par: $5 \times 5 \times 4 = 100$ senhas.

---

### Questão 9 (`f1_09`)
* **Contexto:** Para desativar uma armadilha de dardos, você precisa pressionar um botão em cada um dos 3 totens da sala.
* **Enunciado:** Cada totem possui 4 botões marcados com as estações do ano (Primavera, Verão, Outono, Inverno). De quantas maneiras diferentes você pode apertar um botão em cada totem?
* **Alternativas:**
  * A) 12
  * B) 24
  * **C) 64**
  * D) 81
* **Gabarito:** Alternativa **C**
* **Resolução:** Cada um dos 3 totens oferece 4 escolhas independentes. Pelo PFC: $4 \times 4 \times 4 = 64$ maneiras.

---

### Questão 10 (`f1_10`)
* **Contexto:** Um pergaminho na parede descreve o ritual de invocação de uma ponte luminosa sobre o abismo.
* **Enunciado:** O ritual pede que você acenda 1 tocha entre 5 disponíveis, toque 1 sino entre 3 disponíveis e leia 1 runa entre 7 disponíveis. Quantos rituais distintos podem ser executados?
* **Alternativas:**
  * A) 15
  * B) 35
  * **C) 105**
  * D) 210
* **Gabarito:** Alternativa **C**
* **Resolução:** Multiplicando as escolhas de cada etapa pelo PFC: $5 \times 3 \times 7 = 105$ rituais distintos.

---

### Questão 11 (`f1_11`)
* **Contexto:** Você precisa atravessar uma sala quadrada entrando por uma porta norte e saindo por uma porta sul.
* **Enunciado:** Se há 5 portas na parede norte e 5 portas na parede sul, de quantas formas diferentes você pode entrar pela parede norte e sair pela parede sul?
* **Alternativas:**
  * A) 10
  * B) 20
  * **C) 25**
  * D) 50
* **Gabarito:** Alternativa **C**
* **Resolução:** Há 5 escolhas de porta para entrar e 5 escolhas de porta para sair. Pelo PFC: $5 \times 5 = 25$ trajetos.

---

### Questão 12 (`f1_12`)
* **Contexto:** Dois dados místicos de 6 faces estão sobre um pedestal de obsidiana diante da porta de saída da primeira sala.
* **Enunciado:** Ao lançar esses dois dados (um azul e um vermelho), quantos pares ordenados de resultados diferentes podem aparecer nas faces superiores?
* **Alternativas:**
  * A) 12
  * B) 18
  * C) 30
  * **D) 36**
* **Gabarito:** Alternativa **D**
* **Resolução:** O dado azul tem 6 resultados possíveis e o dado vermelho também tem 6. Pelo PFC: $6 \times 6 = 36$ pares ordenados.

---

### Questão 13 (`f1_13`)
* **Contexto:** Um painel de cristal exige uma sequência de 4 luzes, onde cada luz pode ser ligada ou desligada.
* **Enunciado:** Considerando que cada uma das 4 lâmpadas do painel tem apenas 2 estados possíveis (acesa ou apagada), quantas configurações luminosas distintas o painel pode exibir?
* **Alternativas:**
  * A) 8
  * **B) 16**
  * C) 24
  * D) 32
* **Gabarito:** Alternativa **B**
* **Resolução:** Cada lâmpada tem 2 opções de estado. Para 4 lâmpadas: $2 \times 2 \times 2 \times 2 = 16$ configurações.

---

### Questão 14 (`f1_14`)
* **Contexto:** No último desafio da primeira câmara, um mecanismo pede um código de 2 dígitos ímpares sem repetição.
* **Enunciado:** Usando apenas os algarismos ímpares (1, 3, 5, 7, 9), quantos números de 2 algarismos distintos podem ser formados?
* **Alternativas:**
  * A) 10
  * **B) 20**
  * C) 25
  * D) 30
* **Gabarito:** Alternativa **B**
* **Resolução:** Existem 5 algarismos ímpares. Para o primeiro dígito há 5 opções e, como devem ser distintos, restam 4 opções para o segundo: $5 \times 4 = 20$ números.

---

## 📜 Fase 2 — Biblioteca dos Anagramas (Nível: Básico)
**Conteúdo:** Permutação Simples e com Repetição | **Meta na fase:** 2 acertos | **Total no banco:** 14 questões

### Questão 15 (`f2_01`)
* **Contexto:** Na segunda sala, quatro estátuas de cavaleiros antigos bloqueiam o corredor e precisam ser alinhadas em uma fila de pedestais.
* **Enunciado:** De quantas maneiras diferentes as 4 estátuas distintas podem ser organizadas lado a lado em 4 pedestais?
* **Alternativas:**
  * A) 12
  * B) 16
  * **C) 24**
  * D) 48
* **Gabarito:** Alternativa **C**
* **Resolução:** Trata-se de uma permutação simples de 4 elementos: $P_4 = 4! = 4 \times 3 \times 2 \times 1 = 24$ maneiras.

---

### Questão 16 (`f2_02`)
* **Contexto:** Uma placa de pedra exibe a palavra MAGIA gravada em letras móveis. Para abrir a porta, você deve formar anagramas com ela.
* **Enunciado:** Quantos anagramas distintos podem ser formados utilizando todas as letras da palavra MAGIA?
* **Alternativas:**
  * A) 24
  * **B) 60**
  * C) 120
  * D) 240
* **Gabarito:** Alternativa **B**
* **Resolução:** A palavra MAGIA tem 5 letras, com a letra 'A' repetida 2 vezes. Usamos permutação com repetição: $P_5^{(2)} = \frac{5!}{2!} = \frac{120}{2} = 60$ anagramas.

---

### Questão 17 (`f2_03`)
* **Contexto:** Cinco grimórios de cores diferentes caíram de uma estante encantada e precisam ser recolocados em ordem.
* **Enunciado:** De quantos modos distintos os 5 livros diferentes podem ser enfileirados em uma prateleira?
* **Alternativas:**
  * A) 25
  * B) 60
  * **C) 120**
  * D) 720
* **Gabarito:** Alternativa **C**
* **Resolução:** Permutação simples de 5 elementos distintos: $P_5 = 5! = 5 \times 4 \times 3 \times 2 \times 1 = 120$ modos.

---

### Questão 18 (`f2_04`)
* **Contexto:** Um espelho mágico reflete a palavra PORTA embaralhada e pede o total de combinações possíveis de suas letras.
* **Enunciado:** Quantos anagramas (com ou sem sentido) possui a palavra PORTA?
* **Alternativas:**
  * A) 60
  * B) 100
  * **C) 120**
  * D) 240
* **Gabarito:** Alternativa **C**
* **Resolução:** A palavra PORTA possui 5 letras todas distintas. Logo, o total de anagramas é $P_5 = 5! = 120$.

---

### Questão 19 (`f2_05`)
* **Contexto:** Para atravessar um tabuleiro no chão da biblioteca, você deve dar 6 passos: 4 para o norte e 2 para o leste.
* **Enunciado:** De quantas sequências diferentes você pode ordenar esses 4 passos para o norte (N) e 2 passos para o leste (L)?
* **Alternativas:**
  * A) 12
  * **B) 15**
  * C) 24
  * D) 30
* **Gabarito:** Alternativa **B**
* **Resolução:** É uma permutação com repetição da sequência NNNNLL (6 elementos, com 4 repetidos e 2 repetidos): $\frac{6!}{4! \cdot 2!} = \frac{720}{24 \cdot 2} = 15$ sequências.

---

### Questão 20 (`f2_06`)
* **Contexto:** O busto de um sábio murmura a palavra ARARA e exige saber quantas palavras diferentes suas letras podem formar.
* **Enunciado:** Quantos anagramas distintos existem para a palavra ARARA?
* **Alternativas:**
  * **A) 10**
  * B) 15
  * C) 20
  * D) 60
* **Gabarito:** Alternativa **A**
* **Resolução:** A palavra ARARA tem 5 letras, sendo 3 'A' e 2 'R'. Pela permutação com repetição: $\frac{5!}{3! \cdot 2!} = \frac{120}{6 \cdot 2} = 10$ anagramas.

---

### Questão 21 (`f2_07`)
* **Contexto:** Seis runas elementais distintas estão dispostas em linha sobre um altar de mármore.
* **Enunciado:** De quantas maneiras diferentes podemos reorganizar a ordem dessas 6 runas na linha?
* **Alternativas:**
  * A) 120
  * B) 360
  * **C) 720**
  * D) 5040
* **Gabarito:** Alternativa **C**
* **Resolução:** Permutação simples de 6 elementos distintos: $P_6 = 6! = 6 \times 5 \times 4 \times 3 \times 2 \times 1 = 720$ maneiras.

---

### Questão 22 (`f2_08`)
* **Contexto:** Um cadeado alfabético está travado na palavra CHAVE, mas o mecanismo exige que a letra C permaneça fixa na primeira posição.
* **Enunciado:** Quantos anagramas da palavra CHAVE começam com a letra C?
* **Alternativas:**
  * A) 12
  * **B) 24**
  * C) 60
  * D) 120
* **Gabarito:** Alternativa **B**
* **Resolução:** Com a letra 'C' fixa na 1ª posição, restam 4 letras distintas (H, A, V, E) para permutar nas outras posições: $P_4 = 4! = 24$ anagramas.

---

### Questão 23 (`f2_09`)
* **Contexto:** Uma inscrição rúnica traz a palavra ENIGMA e pede o total de arrumações em que a letra A fique exatamente no final.
* **Enunciado:** Quantos anagramas da palavra ENIGMA terminam com a letra A?
* **Alternativas:**
  * A) 24
  * B) 60
  * **C) 120**
  * D) 720
* **Gabarito:** Alternativa **C**
* **Resolução:** A palavra ENIGMA tem 6 letras distintas. Fixando 'A' na última posição, permutamos as 5 letras restantes: $P_5 = 5! = 120$ anagramas.

---

### Questão 24 (`f2_10`)
* **Contexto:** Sete moedas idênticas em tamanho, mas sendo 4 de ouro e 3 de prata, devem ser empilhadas em uma coluna vertical.
* **Enunciado:** Considerando indistinguíveis as moedas do mesmo metal, quantas pilhas visualmente diferentes podem ser formadas com as 7 moedas?
* **Alternativas:**
  * A) 21
  * **B) 35**
  * C) 42
  * D) 70
* **Gabarito:** Alternativa **B**
* **Resolução:** Permutação de 7 elementos com repetições de 4 (ouro) e 3 (prata): $\frac{7!}{4! \cdot 3!} = \frac{5040}{24 \cdot 6} = 35$ pilhas.

---

### Questão 25 (`f2_11`)
* **Contexto:** Um pedestal gira letras de bronze formando a palavra TESOURO para testar sua lógica.
* **Enunciado:** Quantos anagramas distintos podem ser formados com todas as letras da palavra TESOURO?
* **Alternativas:**
  * A) 1260
  * **B) 2520**
  * C) 5040
  * D) 720
* **Gabarito:** Alternativa **B**
* **Resolução:** A palavra TESOURO possui 7 letras, com apenas a letra 'O' repetida 2 vezes: $P_7^{(2)} = \frac{7!}{2!} = \frac{5040}{2} = 2520$ anagramas.

---

### Questão 26 (`f2_12`)
* **Contexto:** Você encontra 5 chaves de formatos totalmente diferentes penduradas em um quadro linear com 5 ganchos.
* **Enunciado:** De quantas formas diferentes é possível pendurar uma chave em cada um dos 5 ganchos?
* **Alternativas:**
  * A) 20
  * B) 25
  * C) 60
  * **D) 120**
* **Gabarito:** Alternativa **D**
* **Resolução:** Como são 5 chaves distintas para 5 posições, calculamos a permutação simples: $P_5 = 5! = 120$ formas.

---

### Questão 27 (`f2_13`)
* **Contexto:** Uma lápide antiga exibe a palavra BATALHA e desafia você a calcular suas permutações.
* **Enunciado:** Quantos anagramas distintos a palavra BATALHA possui?
* **Alternativas:**
  * A) 420
  * **B) 840**
  * C) 1680
  * D) 5040
* **Gabarito:** Alternativa **B**
* **Resolução:** BATALHA tem 7 letras, sendo que a letra 'A' aparece 3 vezes. Logo: $P_7^{(3)} = \frac{7!}{3!} = \frac{5040}{6} = 840$ anagramas.

---

### Questão 28 (`f2_14`)
* **Contexto:** O mecanismo final da biblioteca exibe os dígitos 1, 1, 2, 2, 3 em blocos soltos.
* **Enunciado:** Quantos números inteiros positivos de 5 algarismos podem ser formados permutando todos esses cinco blocos?
* **Alternativas:**
  * A) 20
  * **B) 30**
  * C) 60
  * D) 120
* **Gabarito:** Alternativa **B**
* **Resolução:** Temos 5 algarismos com dois '1' e dois '2'. Pela permutação com repetição: $\frac{5!}{2! \cdot 2!} = \frac{120}{4} = 30$ números.

---

## 🪞 Fase 3 — Galeria dos Espelhos (Nível: Intermediário)
**Conteúdo:** Arranjo Simples | **Meta na fase:** 2 acertos | **Total no banco:** 13 questões

### Questão 29 (`f3_01`)
* **Contexto:** Na terceira câmara, um cofre mecânico exige uma senha de 3 dígitos distintos escolhidos entre 7 teclas numeradas.
* **Enunciado:** Dispondo dos algarismos 1, 2, 3, 4, 5, 6 e 7, quantas senhas de 3 algarismos distintos podem ser formadas?
* **Alternativas:**
  * A) 35
  * B) 120
  * **C) 210**
  * D) 343
* **Gabarito:** Alternativa **C**
* **Resolução:** A ordem dos dígitos importa e não há repetição, caracterizando um Arranjo Simples: $A_{7,3} = \frac{7!}{(7-3)!} = 7 \times 6 \times 5 = 210$ senhas.

---

### Questão 30 (`f3_02`)
* **Contexto:** Seis guerreiros fantasmagóricos disputam um torneio ilusório na arena central da sala para liberar o portão.
* **Enunciado:** Entre os 6 guerreiros, de quantas maneiras diferentes pode ser formado o pódio com 1º, 2º e 3º lugares?
* **Alternativas:**
  * A) 20
  * B) 60
  * **C) 120**
  * D) 216
* **Gabarito:** Alternativa **C**
* **Resolução:** Como as posições (1º, 2º e 3º) são distintas, a ordem importa: $A_{6,3} = 6 \times 5 \times 4 = 120$ pódios possíveis.

---

### Questão 31 (`f3_03`)
* **Contexto:** Um altar possui 3 nichos numerados (Esquerda, Centro e Direita) e há 8 cristais de cores diferentes sobre uma bandeja.
* **Enunciado:** De quantos modos distintos podemos colocar 1 cristal em cada um dos 3 nichos, usando cristais diferentes?
* **Alternativas:**
  * A) 56
  * B) 168
  * **C) 336**
  * D) 512
* **Gabarito:** Alternativa **C**
* **Resolução:** Cada nicho tem uma posição específica, então a ordem importa: $A_{8,3} = 8 \times 7 \times 6 = 336$ modos.

---

### Questão 32 (`f3_04`)
* **Contexto:** Você precisa criar uma sequência de ataque com 4 feitiços diferentes escolhidos de um pergaminho que contém 6 feitiços.
* **Enunciado:** Sabendo que a ordem em que os feitiços são lançados altera o efeito e nenhum pode ser repetido, quantas sequências de 4 feitiços existem?
* **Alternativas:**
  * A) 15
  * B) 120
  * **C) 360**
  * D) 720
* **Gabarito:** Alternativa **C**
* **Resolução:** Arranjo simples de 6 elementos tomados 4 a 4: $A_{6,4} = 6 \times 5 \times 4 \times 3 = 360$ sequências.

---

### Questão 33 (`f3_05`)
* **Contexto:** Um painel de pedra possui 9 letras rúnicas distintas. A fechadura abre com uma palavra-chave de 2 letras diferentes.
* **Enunciado:** Quantas palavras-chave de 2 letras distintas podem ser formadas a partir dessas 9 letras?
* **Alternativas:**
  * A) 36
  * **B) 72**
  * C) 81
  * D) 90
* **Gabarito:** Alternativa **B**
* **Resolução:** A ordem das letras diferencia a palavra-chave (ex: AB $\neq$ BA). Logo: $A_{9,2} = 9 \times 8 = 72$ palavras-chave.

---

### Questão 34 (`f3_06`)
* **Contexto:** O espírito do alquimista pede que você enfileire 3 poções distintas em um suporte de 5 espaços numerados de 1 a 5.
* **Enunciado:** De quantas maneiras diferentes as 3 poções podem ocupar 3 dos 5 espaços numerados?
* **Alternativas:**
  * A) 10
  * B) 30
  * **C) 60**
  * D) 125
* **Gabarito:** Alternativa **C**
* **Resolução:** Cada poção é distinta e ocupará um espaço numerado específico: $A_{5,3} = 5 \times 4 \times 3 = 60$ maneiras.

---

### Questão 35 (`f3_07`)
* **Contexto:** Uma roda dentada exibe os algarismos 1, 2, 3, 4, 5, 6, 7, 8 e 9. O mecanismo exige um número par de 3 algarismos distintos.
* **Enunciado:** Quantos números pares de 3 algarismos distintos podem ser formados com os dígitos de 1 a 9?
* **Alternativas:**
  * A) 168
  * **B) 224**
  * C) 288
  * D) 504
* **Gabarito:** Alternativa **B**
* **Resolução:** Para ser par, o último algarismo tem 4 opções (2, 4, 6 ou 8). Sem repetir dígitos, restam 8 opções para o 1º e 7 para o 2º: $8 \times 7 \times 4 = 224$ números.

---

### Questão 36 (`f3_08`)
* **Contexto:** Um tabuleiro de teletransporte possui 10 casas numeradas de 1 a 10. Dois cristais (um rubi e uma safira) devem ser colocados em casas diferentes.
* **Enunciado:** De quantos modos distintos podemos posicionar o rubi e a safira nas 10 casas sem que ocupem a mesma casa?
* **Alternativas:**
  * A) 45
  * **B) 90**
  * C) 100
  * D) 120
* **Gabarito:** Alternativa **B**
* **Resolução:** Como os cristais são diferentes (rubi e safira), trocar suas casas gera uma configuração nova: $A_{10,2} = 10 \times 9 = 90$ modos.

---

### Questão 37 (`f3_09`)
* **Contexto:** Para abrir o cofre do tesouro menor, você deve formar um número de 4 algarismos distintos usando os dígitos 0, 1, 2, 3, 4 e 5.
* **Enunciado:** Lembrando que um número de 4 algarismos não pode começar com zero, quantos números distintos podem ser formados?
* **Alternativas:**
  * A) 240
  * **B) 300**
  * C) 360
  * D) 720
* **Gabarito:** Alternativa **B**
* **Resolução:** O 1º dígito não pode ser 0 (5 opções). Para os 3 dígitos seguintes, arranjamos os 5 algarismos restantes: $5 \times A_{5,3} = 5 \times (5 \times 4 \times 3) = 300$ números.

---

### Questão 38 (`f3_10`)
* **Contexto:** Sete bandeiras de clãs diferentes estão guardadas em um baú. Você deve hastear 4 delas em 4 mastros alinhados da esquerda para a direita.
* **Enunciado:** De quantas maneiras diferentes as 4 bandeiras podem ser hasteadas nos 4 mastros?
* **Alternativas:**
  * A) 35
  * B) 210
  * **C) 840**
  * D) 2401
* **Gabarito:** Alternativa **C**
* **Resolução:** A ordem nos mastros importa e as bandeiras são distintas: $A_{7,4} = 7 \times 6 \times 5 \times 4 = 840$ maneiras.

---

### Questão 39 (`f3_11`)
* **Contexto:** Um enigma sonoro exige que você toque uma melodia de 3 notas musicais diferentes escolhidas entre as 7 notas naturais (Dó, Ré, Mi, Fá, Sol, Lá, Si).
* **Enunciado:** Quantas melodias distintas de 3 notas diferentes podem ser tocadas?
* **Alternativas:**
  * A) 35
  * B) 105
  * **C) 210**
  * D) 343
* **Gabarito:** Alternativa **C**
* **Resolução:** Em uma melodia, a ordem das notas define a música: $A_{7,3} = 7 \times 6 \times 5 = 210$ melodias.

---

### Questão 40 (`f3_12`)
* **Contexto:** Cinco aventureiros aprisionados anteriormente deixaram uma mensagem: apenas 2 cargos (Líder e Batedor) podem ser atribuídos para abrir a porta.
* **Enunciado:** Entre 8 personagens disponíveis, de quantas maneiras distintas podemos escolher 1 Líder e 1 Batedor (pessoas diferentes)?
* **Alternativas:**
  * A) 28
  * **B) 56**
  * C) 64
  * D) 112
* **Gabarito:** Alternativa **B**
* **Resolução:** Os cargos são distintos, logo a ordem importa: $A_{8,2} = 8 \times 7 = 56$ maneiras.

---

### Questão 41 (`f3_13`)
* **Contexto:** O último cadeado da Galeria dos Espelhos pede um número ímpar de 3 algarismos distintos formado pelos dígitos 1, 2, 3, 4 e 5.
* **Enunciado:** Quantos números ímpares de 3 algarismos distintos podem ser formados com esses 5 dígitos?
* **Alternativas:**
  * A) 24
  * **B) 36**
  * C) 48
  * D) 60
* **Gabarito:** Alternativa **B**
* **Resolução:** O último algarismo deve ser ímpar (1, 3 ou 5: 3 opções). Para os dois primeiros lugares, arranjamos os 4 dígitos restantes: $A_{4,2} \times 3 = (4 \times 3) \times 3 = 36$ números.

---

## 🔮 Fase 4 — Santuário das Runas (Nível: Avançado)
**Conteúdo:** Combinação Simples | **Meta na fase:** 3 acertos | **Total no banco:** 13 questões

### Questão 42 (`f4_01`)
* **Contexto:** Na quarta câmara, você encontra 8 estatuetas de criaturas místicas e precisa colocar 3 delas juntas dentro de um caldeirão de sacrifício.
* **Enunciado:** Como todas serão colocadas juntas ao mesmo tempo, a ordem não importa. De quantas maneiras diferentes você pode escolher 3 das 8 estatuetas?
* **Alternativas:**
  * A) 24
  * **B) 56**
  * C) 168
  * D) 336
* **Gabarito:** Alternativa **B**
* **Resolução:** Como a ordem de escolha não altera o conjunto no caldeirão, usamos Combinação Simples: $C_{8,3} = \frac{8!}{3! \cdot 5!} = \frac{8 \times 7 \times 6}{6} = 56$ maneiras.

---

### Questão 43 (`f4_02`)
* **Contexto:** Sete espíritos guardiões oferecem ajuda, mas o selo da porta permite convocar apenas um grupo de 4 espíritos sem hierarquia entre eles.
* **Enunciado:** Quantos grupos diferentes de 4 espíritos podem ser formados a partir dos 7 disponíveis?
* **Alternativas:**
  * A) 21
  * B) 28
  * **C) 35**
  * D) 210
* **Gabarito:** Alternativa **C**
* **Resolução:** Combinação simples de 7 elementos tomados 4 a 4: $C_{7,4} = \frac{7!}{4! \cdot 3!} = \frac{7 \times 6 \times 5}{6} = 35$ grupos.

---

### Questão 44 (`f4_03`)
* **Contexto:** Um tabuleiro estelar desenhado no teto possui 9 estrelas brilhantes, sendo que quaisquer 3 delas nunca estão alinhadas.
* **Enunciado:** Quantos triângulos distintos podem ser formados ligando 3 dessas 9 estrelas como vértices?
* **Alternativas:**
  * A) 27
  * **B) 84**
  * C) 252
  * D) 504
* **Gabarito:** Alternativa **B**
* **Resolução:** Um triângulo é determinado por 3 vértices não colineares, independentemente da ordem: $C_{9,3} = \frac{9 \times 8 \times 7}{3!} = \frac{504}{6} = 84$ triângulos.

---

### Questão 45 (`f4_04`)
* **Contexto:** Em uma mesa alquímica há 10 ingredientes raros. Uma poção de revelação exige misturar exatamente 2 ingredientes quaisquer.
* **Enunciado:** Quantas combinações distintas de 2 ingredientes podem ser feitas a partir dos 10 disponíveis?
* **Alternativas:**
  * A) 20
  * **B) 45**
  * C) 90
  * D) 100
* **Gabarito:** Alternativa **B**
* **Resolução:** A mistura de A com B é igual à de B com A. Logo: $C_{10,2} = \frac{10 \times 9}{2!} = 45$ combinações.

---

### Questão 46 (`f4_05`)
* **Contexto:** Seis emissários de reinos antigos estão reunidos em círculo e cada um deve apertar a mão de todos os outros uma única vez.
* **Enunciado:** Quantos apertos de mão ocorrerão ao todo entre os 6 emissários?
* **Alternativas:**
  * A) 12
  * **B) 15**
  * C) 30
  * D) 36
* **Gabarito:** Alternativa **B**
* **Resolução:** Cada aperto de mão envolve um par de pessoas (sem ordem): $C_{6,2} = \frac{6 \times 5}{2} = 15$ apertos de mão.

---

### Questão 47 (`f4_06`)
* **Contexto:** Você encontrou um grimório com 12 feitiços defensivos, mas seu anel arcano só consegue armazenar 3 feitiços simultaneamente.
* **Enunciado:** De quantos modos distintos você pode escolher os 3 feitiços que ficarão armazenados no anel?
* **Alternativas:**
  * A) 36
  * B) 132
  * **C) 220**
  * D) 1320
* **Gabarito:** Alternativa **C**
* **Resolução:** Escolha de um subconjunto de 3 feitiços entre 12: $C_{12,3} = \frac{12 \times 11 \times 10}{3!} = \frac{1320}{6} = 220$ modos.

---

### Questão 48 (`f4_07`)
* **Contexto:** Um mosaico no chão mostra um octógono regular com todos os seus 8 vértices conectados por linhas douradas.
* **Enunciado:** Quantos segmentos de reta ao todo (incluindo lados e diagonais) ligam pares de vértices desse octógono?
* **Alternativas:**
  * A) 16
  * B) 20
  * **C) 28**
  * D) 56
* **Gabarito:** Alternativa **C**
* **Resolução:** Cada par de vértices define um único segmento de reta: $C_{8,2} = \frac{8 \times 7}{2} = 28$ segmentos (8 lados + 20 diagonais).

---

### Questão 49 (`f4_08`)
* **Contexto:** Para desbloquear o selo da sabedoria, você deve selecionar 5 livros dentre 9 disponíveis para colocar em uma balança mágica.
* **Enunciado:** De quantas maneiras diferentes esse conjunto de 5 livros pode ser escolhido?
* **Alternativas:**
  * A) 45
  * **B) 126**
  * C) 252
  * D) 15120
* **Gabarito:** Alternativa **B**
* **Resolução:** Combinação simples: $C_{9,5} = \frac{9!}{5! \cdot 4!} = \frac{9 \times 8 \times 7 \times 6}{24} = 126$ maneiras.

---

### Questão 50 (`f4_09`)
* **Contexto:** Um cofre rúnico possui 8 botões e abre quando exatamente 6 deles são mantidos pressionados ao mesmo tempo.
* **Enunciado:** Quantos grupos diferentes de 6 botões podem ser escolhidos para serem pressionados simultaneamente?
* **Alternativas:**
  * A) 14
  * **B) 28**
  * C) 48
  * D) 56
* **Gabarito:** Alternativa **B**
* **Resolução:** Escolher 6 botões para pressionar equivale a escolher 2 para deixar soltos: $C_{8,6} = C_{8,2} = \frac{8 \times 7}{2} = 28$ grupos.

---

### Questão 51 (`f4_10`)
* **Contexto:** Um baralho arcano reduzido possui 10 cartas distintas. Você precisa comprar uma mão inicial com 4 cartas.
* **Enunciado:** Quantas mãos diferentes de 4 cartas podem ser formadas a partir desse baralho de 10 cartas?
* **Alternativas:**
  * A) 40
  * B) 120
  * **C) 210**
  * D) 5040
* **Gabarito:** Alternativa **C**
* **Resolução:** A ordem das cartas na mão não importa: $C_{10,4} = \frac{10 \times 9 \times 8 \times 7}{4!} = \frac{5040}{24} = 210$ mãos.

---

### Questão 52 (`f4_11`)
* **Contexto:** Em uma parede há 7 pontos luminosos formando um heptágono convexo.
* **Enunciado:** Quantas diagonais possui esse polígono de 7 lados?
* **Alternativas:**
  * **A) 14**
  * B) 21
  * C) 28
  * D) 35
* **Gabarito:** Alternativa **A**
* **Resolução:** O total de segmentos ligando 2 vértices é $C_{7,2} = 21$. Subtraindo os 7 lados do polígono, temos $21 - 7 = 14$ diagonais.

---

### Questão 53 (`f4_12`)
* **Contexto:** Você precisa formar uma equipe de expedição com 3 membros escolhidos entre 11 aventureiros petrificados que podem ser despertados.
* **Enunciado:** Sem distinção de cargos, quantas equipes diferentes de 3 membros podem ser formadas?
* **Alternativas:**
  * A) 33
  * B) 110
  * **C) 165**
  * D) 990
* **Gabarito:** Alternativa **C**
* **Resolução:** Como não há cargos distintos, a ordem não importa: $C_{11,3} = \frac{11 \times 10 \times 9}{3!} = \frac{990}{6} = 165$ equipes.

---

### Questão 54 (`f4_13`)
* **Contexto:** O último enigma antes do salão do Chefão envolve 6 runas de fogo e 4 runas de água. Você precisa escolher apenas 3 runas de fogo.
* **Enunciado:** De quantas maneiras distintas você pode escolher um conjunto de 3 runas de fogo dentre as 6 disponíveis?
* **Alternativas:**
  * A) 15
  * **B) 20**
  * C) 60
  * D) 120
* **Gabarito:** Alternativa **B**
* **Resolução:** Como o pedido restringe-se às 6 runas de fogo: $C_{6,3} = \frac{6 \times 5 \times 4}{3!} = \frac{120}{6} = 20$ maneiras.

---

## 👑 Fase 5 — Trono do Arquimago Malakor / Chefão Final (Nível: Difícil)
**Conteúdo:** Problemas com Restrições e Integração de Conceitos | **Meta na fase:** 4 acertos | **Total no banco:** 13 questões

### Questão 55 (`f5_01`)
* **Contexto:** O Arquimago Malakor ergue seu primeiro escudo invocando uma guarda de elite com 5 magos e 4 guerreiros.
* **Enunciado:** Para romper o escudo, você deve calcular quantas comissões distintas de 4 guardas podem ser formadas contendo exatamente 2 magos e 2 guerreiros.
* **Alternativas:**
  * A) 16
  * B) 40
  * **C) 60**
  * D) 126
* **Gabarito:** Alternativa **C**
* **Resolução:** Escolhemos 2 magos entre 5 ($C_{5,2} = 10$) e 2 guerreiros entre 4 ($C_{4,2} = 6$). Pelo PFC: $10 \times 6 = 60$ comissões.

---

### Questão 56 (`f5_02`)
* **Contexto:** Malakor conjura 6 esferas de energia em linha, mas duas delas (Alfa e Ômega) são instáveis e precisam ficar sempre juntas.
* **Enunciado:** De quantas maneiras diferentes as 6 esferas distintas podem ser alinhadas de modo que Alfa e Ômega permaneçam sempre lado a lado?
* **Alternativas:**
  * A) 120
  * **B) 240**
  * C) 480
  * D) 720
* **Gabarito:** Alternativa **B**
* **Resolução:** Tratamos Alfa e Ômega como um único bloco. Permutamos 5 elementos (4 esferas + 1 bloco): $5! = 120$. Como Alfa e Ômega podem trocar de lugar entre si ($2! = 2$), temos $120 \times 2 = 240$ maneiras.

---

### Questão 57 (`f5_03`)
* **Contexto:** Malakor lança uma maldição usando as letras da palavra ESCAPAR, exigindo que todas as vogais fiquem juntas.
* **Enunciado:** Quantos anagramas da palavra ESCAPAR possuem todas as vogais juntas?
* **Alternativas:**
  * A) 180
  * **B) 360**
  * C) 720
  * D) 2520
* **Gabarito:** Alternativa **B**
* **Resolução:** As vogais são E, A, A. Unindo-as em um bloco, permutamos 5 elementos (S, C, P, R e o bloco): $5! = 120$. Internamente, o bloco EAA permuta de $\frac{3!}{2!} = 3$ modos. Total: $120 \times 3 = 360$ anagramas.

---

### Questão 58 (`f5_04`)
* **Contexto:** Para contra-atacar o raio sombrio do chefão, você precisa escolher 3 runas entre 5 de luz e 4 de sombra, garantindo pelo menos 1 runa de luz.
* **Enunciado:** De quantos modos distintos você pode escolher 3 runas dentre as 9 disponíveis de modo que haja pelo menos 1 runa de luz?
* **Alternativas:**
  * A) 60
  * B) 74
  * **C) 80**
  * D) 84
* **Gabarito:** Alternativa **C**
* **Resolução:** Usamos o complementar: do total de grupos de 3 runas ($C_{9,3} = 84$), subtraímos os grupos que não têm nenhuma runa de luz, ou seja, só de sombra ($C_{4,3} = 4$). Assim: $84 - 4 = 80$ modos.

---

### Questão 59 (`f5_05`)
* **Contexto:** O trono de Malakor é cercado por 5 pilares onde devem ser colocados 3 cristais escolhidos dentre 6 disponíveis, e depois ativados em uma ordem específica.
* **Enunciado:** Você deve primeiro escolher 3 dos 6 cristais e depois definir a ordem de ativação deles. Quantas sequências de ativação diferentes existem?
* **Alternativas:**
  * A) 20
  * B) 60
  * **C) 120**
  * D) 720
* **Gabarito:** Alternativa **C**
* **Resolução:** Integramos Combinação e Permutação: escolhemos 3 cristais entre 6 ($C_{6,3} = 20$) e permutamos sua ordem de ativação ($3! = 6$). Total: $20 \times 6 = 120$ sequências.

---

### Questão 60 (`f5_06`)
* **Contexto:** Malakor invoca 5 demônios menores (A, B, C, D, E) em fila, mas proíbe que A e B fiquem lado a lado para evitar que se fundam.
* **Enunciado:** De quantas maneiras diferentes os 5 demônios podem ser enfileirados de modo que A e B NÃO fiquem juntos?
* **Alternativas:**
  * A) 48
  * B) 60
  * **C) 72**
  * D) 96
* **Gabarito:** Alternativa **C**
* **Resolução:** Total de permutações dos 5 demônios: $5! = 120$. Permutações com A e B juntos (bloco AB + 3 demônios): $4! \times 2! = 48$. Subtraindo: $120 - 48 = 72$ maneiras.

---

### Questão 61 (`f5_07`)
* **Contexto:** O escudo rúnico do Arquimago exige uma senha de 4 letras distintas formada por 2 consoantes e 2 vogais.
* **Enunciado:** Dispondo de 5 consoantes e 3 vogais, quantas senhas de 4 letras distintas podem ser criadas com exatamente 2 consoantes e 2 vogais em qualquer ordem?
* **Alternativas:**
  * A) 30
  * B) 180
  * C) 360
  * **D) 720**
* **Gabarito:** Alternativa **D**
* **Resolução:** 1º) Escolhemos 2 consoantes: $C_{5,2} = 10$. 2º) Escolhemos 2 vogais: $C_{3,2} = 3$. 3º) Permutamos as 4 letras escolhidas: $4! = 24$. Pelo PFC: $10 \times 3 \times 24 = 720$ senhas.

---

### Questão 62 (`f5_08`)
* **Contexto:** Malakor tenta confundir sua mente com 7 pergaminhos: 4 vermelhos e 3 azuis. Você deve escolher 4 pergaminhos com maioria vermelha.
* **Enunciado:** Quantas escolhas distintas de 4 pergaminhos possuem mais pergaminhos vermelhos do que azuis?
* **Alternativas:**
  * A) 12
  * **B) 13**
  * C) 18
  * D) 35
* **Gabarito:** Alternativa **B**
* **Resolução:** Para haver mais vermelhos que azuis em um grupo de 4, temos dois casos: (3 vermelhos e 1 azul) $= C_{4,3} \times C_{3,1} = 4 \times 3 = 12$; ou (4 vermelhos e 0 azuis) $= C_{4,4} \times C_{3,0} = 1 \times 1 = 1$. Somando: $12 + 1 = 13$ escolhas.

---

### Questão 63 (`f5_09`)
* **Contexto:** O cetro do chefão dispara raios segundo os anagramas da palavra MAGO que começam com vogal ou terminam com consoante.
* **Enunciado:** Quantos anagramas da palavra MAGO começam com vogal OU terminam com consoante?
* **Alternativas:**
  * A) 12
  * **B) 16**
  * C) 20
  * D) 24
* **Gabarito:** Alternativa **B**
* **Resolução:** Pelo Princípio da Inclusão-Exclusão: anagramas que começam com vogal (A ou O) $= 2 \times 3! = 12$; que terminam com consoante (M ou G) $= 3! \times 2 = 12$; e que satisfazem ambas as condições $= 2 \times 2! \times 2 = 8$. Logo: $12 + 12 - 8 = 16$ anagramas.

---

### Questão 64 (`f5_10`)
* **Contexto:** Seis guerreiros espectrais (entre eles o Capitão) avançam contra você, mas apenas 4 cabem na ponte estreita em fila.
* **Enunciado:** Quantas filas diferentes de 4 guerreiros podem ser formadas dentre os 6, de modo que o Capitão esteja obrigatoriamente presente na fila?
* **Alternativas:**
  * A) 60
  * B) 120
  * **C) 240**
  * D) 360
* **Gabarito:** Alternativa **C**
* **Resolução:** Como o Capitão é obrigatório, escolhemos outros 3 guerreiros entre os 5 restantes ($C_{5,3} = 10$) e organizamos os 4 na fila ($4! = 24$). Total: $10 \times 24 = 240$ filas.

---

### Questão 65 (`f5_11`)
* **Contexto:** O penúltimo selo de Malakor exibe 8 runas: 5 de ataque e 3 de defesa. Você deve selecionar 4 runas, mas duas runas específicas de ataque (Fúria e Trovão) não podem ser escolhidas juntas.
* **Enunciado:** De quantos modos distintos você pode escolher 4 runas dentre as 8 disponíveis sem que Fúria e Trovão estejam ambas no grupo?
* **Alternativas:**
  * A) 40
  * **B) 55**
  * C) 60
  * D) 70
* **Gabarito:** Alternativa **B**
* **Resolução:** Total de escolhas sem restrição: $C_{8,4} = 70$. Escolhas proibidas (com Fúria e Trovão juntas, restando escolher 2 das outras 6): $C_{6,2} = 15$. Subtraindo: $70 - 15 = 55$ modos.

---

### Questão 66 (`f5_12`)
* **Contexto:** Com apenas um escudo restante, Malakor cria um código de 4 algarismos distintos usando os dígitos 1, 2, 3, 4, 5 e 6, exigindo que o número seja maior que 4000.
* **Enunciado:** Quantos números de 4 algarismos distintos maiores que 4000 podem ser formados com os dígitos de 1 a 6?
* **Alternativas:**
  * A) 120
  * **B) 180**
  * C) 240
  * D) 360
* **Gabarito:** Alternativa **B**
* **Resolução:** O 1º algarismo deve ser 4, 5 ou 6 (3 opções). Para as 3 posições restantes, arranjamos os 5 dígitos que sobraram: $3 \times A_{5,3} = 3 \times (5 \times 4 \times 3) = 180$ números.

---

### Questão 67 (`f5_13`)
* **Contexto:** O golpe final! O coração arcano de Malakor possui 6 cristais (4 rubis idênticos e 2 safiras idênticas) que devem ser inseridos em 4 encaixes em linha.
* **Enunciado:** Quantas sequências visualmente distintas de 4 cristais podem ser formadas escolhendo 4 desses 6 cristais (4 rubis iguais e 2 safiras iguais) e colocando-os em fila?
* **Alternativas:**
  * A) 6
  * **B) 11**
  * C) 15
  * D) 24
* **Gabarito:** Alternativa **B**
* **Resolução:** Dividimos nos 3 casos possíveis de composição dos 4 cristais: (4 rubis) $= \frac{4!}{4!} = 1$; (3 rubis e 1 safira) $= \frac{4!}{3! \cdot 1!} = 4$; (2 rubis e 2 safiras) $= \frac{4!}{2! \cdot 2!} = 6$. Somando os casos: $1 + 4 + 6 = 11$ sequências.