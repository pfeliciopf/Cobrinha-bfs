Cobrinha • BFS e ciclo dinâmico
Números BFS mostra a distância em passos desde a cabeça (0) pelas casas livres. Ver rota destaca o caminho planejado em azul.

Abra Cobrinha.html no navegador. O jogo funciona offline. Selecione 5 passos/s para estudar as curvas ou 5.000 passos/s para assistir a uma partida rápida. A velocidade real depende do computador.

Para estudar o Python, execute python main.py com Tkinter instalado.
Para simular 40 partidas sem abrir a janela, execute python testar.py com Python 3, sem a opção -O. Cada linha mostra a semente, os movimentos gastos nos quatro blocos de maçãs (100, 100, 100 e 97) e o total.

Como funciona
A lista rota começa na cabeça, percorre as casas livres uma vez e termina na cauda. Com o corpo, forma um ciclo hamiltoniano. As trocas de blocos só são aceitas se preservarem as conexões entre casas vizinhas e aproximarem a maçã. A BFS mede a menor distância pelas casas livres naquele instante. Quando a rota atinge essa distância, a busca por trocas pode parar.

Depois de cada passo sem comer, a primeira casa sai da lista e a nova cauda entra no fim. A posição da maçã na lista diminui pelo menos um a cada passo. Assim, enquanto a rota permanecer válida, a cobra não fica rodando em círculos. As trocas são locais e podem deixar de encontrar trajetos mais curtos.

Comparação
resultados.csv contém as contagens em Python para a versão Cobrinha-otimizada e a nova, com sementes de 0 a 39 e tabuleiro 20 x 20. As duas sorteiam entre casas livres na mesma ordem de referência. Os corpos ocupam casas diferentes, então a mesma semente não garante maçãs nas mesmas posições. O HTML usa o sorteio próprio do navegador.
