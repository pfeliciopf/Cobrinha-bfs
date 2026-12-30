# 🐍 Cobrinha autônoma com BFS e ciclo hamiltoniano dinâmico

A cobra joga sozinha em um tabuleiro de **20 × 20 casas**. Ela começa com três segmentos e precisa comer **397 maçãs** para preencher o tabuleiro. O desafio é chegar rápido à próxima maçã sem fechar a própria saída.

## Como executar

**No navegador**, baixe [Cobrinha.html](Cobrinha.html) e abra o arquivo com dois cliques. O jogo funciona offline.

**Em Python**, use Python 3 com Tkinter. Abra o terminal na pasta do projeto e execute o comando abaixo.

```bash
python main.py
```

No Windows, você também pode usar `py main.py`.

## Controles

| Controle | Função |
| --- | --- |
| Pausar / Continuar | Congela a partida para estudar o tabuleiro ou retoma o jogo. |
| Reiniciar | Começa uma nova partida e zera os contadores. |
| Ver rota | Destaca em azul o caminho planejado até a maçã. |
| Números BFS | Mostra a distância mínima da cabeça até cada casa livre. |
| Velocidade | Ajusta o ritmo de 1 a 5.000 passos por segundo, conforme o desempenho do computador. |

## Como a cobra escolhe o caminho

A **busca em largura** (BFS, do inglês *Breadth-First Search*) começa na cabeça, marcada com zero. Ela visita primeiro as casas livres a um passo de distância, depois as que ficam a dois passos e assim por diante. A busca considera apenas movimentos horizontais e verticais e trata o corpo como obstáculo.

O **ciclo hamiltoniano** é um percurso fechado que visita cada casa uma única vez antes de voltar ao início. O corpo ocupa parte desse ciclo. O restante liga a cabeça à cauda passando por todas as casas livres.

A cada cinco movimentos e sempre que surge uma maçã, a cobra tenta trocar trechos do percurso de lugar. Ela aceita uma troca quando consegue chegar à maçã em menos passos e manter o caminho completo até a cauda. Quando a distância planejada iguala o mínimo calculado pela BFS, a busca por atalhos termina.

### Por que a rota azul às vezes dá uma volta?

Pause a partida e ative **Ver rota** e **Números BFS**. Se a maçã mostrar o número 4, existe um caminho de quatro passos até ela naquele instante. Esse caminho pode deixar a cobra presa depois de crescer. A rota azul pode ser mais longa porque também preserva uma saída.

Enquanto a maçã permanece no mesmo lugar, cada movimento reduz em pelo menos um passo a distância que falta no percurso planejado. Isso evita que a cobra fique andando em círculos atrás da cauda.

## Testes automáticos

Para simular 40 partidas sem abrir a interface gráfica, mantenha [testar.py](testar.py) e [main.py](main.py) na mesma pasta e execute o comando abaixo.

```bash
python testar.py
```

O teste usa as sementes de 0 a 39 e verifica colisões, continuidade da rota e preenchimento das 400 casas. Cada linha mostra a semente, os movimentos gastos em quatro etapas de 100, 100, 100 e 97 maçãs e o total da partida.

### Resultados no tabuleiro 20 × 20

| Estratégia | Vitórias | Média de movimentos por partida |
| --- | ---: | ---: |
| Ciclo fixo com atalhos | 40/40 | 30.948 |
| Ciclo dinâmico com BFS | 40/40 | 12.462 |

O ciclo dinâmico reduziu a média de movimentos em **59,7%** nessa comparação. As duas versões usaram as mesmas sementes, mas as maçãs podem aparecer em posições diferentes porque a cobra ocupa casas diferentes. As trocas locais não garantem o menor número possível de movimentos para a partida inteira.
