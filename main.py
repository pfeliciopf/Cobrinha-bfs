"""Cobrinha autônoma • Python 3. Execute python main.py para abrir o jogo."""
from collections import deque
from random import Random

LADO = 20
TOTAL = LADO * LADO
REPLANEJAR = 5  # em movimentos, ou assim que aparecer outra maçã


def criar_ciclo():
    # A coluna esquerda fecha o zigue-zague de um tabuleiro de lado par.
    assert LADO >= 4 and LADO % 2 == 0
    ciclo = [(0, 0)]
    for y in range(LADO):
        linha = [(x, y) for x in range(1, LADO)]
        ciclo.extend(linha if y % 2 == 0 else linha[::-1])
    return ciclo + [(0, y) for y in range(LADO - 1, 0, -1)]


# Cada casa recebe um número fixo para facilitar as buscas e os testes.
CASAS = criar_ciclo()
ID = {xy: i for i, xy in enumerate(CASAS)}
DIRECOES = [(0, -1), (0, 1), (-1, 0), (1, 0)]
VIZINHOS = [[ID[x+dx, y+dy] for dx, dy in DIRECOES if (x+dx, y+dy) in ID]
            for x, y in CASAS]


def lados_opostos():
    # Para cada passo u -> v, achar o lado paralelo de cada quadrado
    # 2x2 vizinho, percorrido no sentido inverso.
    opostos = {}
    for u, (x, y) in enumerate(CASAS):
        for v in VIZINHOS[u]:
            a, b = CASAS[v]
            pares = []
            for dx, dy in DIRECOES:
                if dx*(a-x) + dy*(b-y) != 0:
                    continue
                p, q = (a+dx, b+dy), (x+dx, y+dy)
                if p in ID and q in ID:
                    pares.append((ID[p], ID[q]))
            opostos[u, v] = pares
    return opostos


OPOSTOS = lados_opostos()


def bfs(rota, maca, mostrar=False):
    """Menor distância atual sem passar pelo corpo ou pela cauda."""
    livres = set(rota[1:-1])
    fila = deque([(rota[0], 0)])
    distancias = {rota[0]: 0}
    while fila:
        casa, passos = fila.popleft()
        for vizinha in VIZINHOS[casa]:
            if not mostrar and vizinha == maca:
                return passos + 1
            if vizinha in livres:
                if mostrar:
                    distancias[vizinha] = passos + 1
                livres.remove(vizinha)
                fila.append((vizinha, passos + 1))
    if mostrar:
        return distancias
    raise RuntimeError("A rota perdeu a conexão com a maçã")


def melhor_troca(rota, alvo, minimo):
    pos = [-1] * TOTAL
    for i, casa in enumerate(rota):
        pos[casa] = i

    # Cada par guarda os índices de dois passos paralelos e opostos.
    pares = []
    for i, passo in enumerate(zip(rota, rota[1:])):
        if i >= alvo:
            break
        for u, v in OPOSTOS[passo]:
            j = pos[u]
            if j > i and pos[v] == j + 1:
                pares.append((i, j))

    # Dois pares intercalados (a,c) e (b,d) permitem reconectar o
    # caminho A B C D E como A D C B E, preservando as duas pontas.
    # Só muda a ordem dos blocos. Nenhuma casa é pulada ou duplicada.
    melhor = alvo
    troca = None
    for h, (a, c) in enumerate(pares):
        if a >= melhor:
            break
        for b, d in pares[h+1:]:
            if b >= c:
                break
            if b == a or d <= c or d < alvo:
                continue
            # A maçã está em D ou C. Calcular o novo índice sem copiar a rota.
            if alvo > c:
                custo = alvo - (c - a)
            else:
                custo = alvo - (b - a) + (d - c)
            if custo < melhor:
                melhor = custo
                troca = (a+1, b+1, c+1, d+1)
                if custo == minimo:
                    return troca
    return troca


def encurtar(rota, maca):
    minimo = bfs(rota, maca)
    alvo = rota.index(maca)
    while alvo > minimo:
        troca = melhor_troca(rota, alvo, minimo)
        if troca is None:
            break
        a, b, c, d = troca
        rota = rota[:a] + rota[c:d] + rota[b:c] + rota[a:b] + rota[d:]
        alvo = rota.index(maca)
    return rota


class Jogo:
    def __init__(self, semente=None):
        self.sorteio = Random(semente)
        self.cobra = deque([5, 4, 3])
        # Da cabeça até a cauda, visitando TODAS as casas livres uma vez.
        self.rota = list(range(5, TOTAL)) + [0, 1, 2, 3]
        self.movimentos = 0
        self.ate_replanejar = 0
        self.sortear()

    def sortear(self):
        ocupadas = set(self.cobra)
        livres = [i for i in range(TOTAL) if i not in ocupadas]
        self.maca = self.sorteio.choice(livres) if livres else None

    def avancar(self):
        if self.maca is None:
            return
        if not self.ate_replanejar:
            self.rota = encurtar(self.rota, self.maca)
            self.ate_replanejar = REPLANEJAR
        self.ate_replanejar -= 1
        self.rota.pop(0)
        self.cobra.appendleft(self.rota[0])
        self.movimentos += 1
        if self.cobra[0] == self.maca:
            self.sortear()
            self.ate_replanejar = 0
        else:
            # A cauda antiga fica livre e a nova fecha o ciclo.
            self.cobra.pop()
            self.rota.append(self.cobra[-1])


def iniciar():
    import tkinter as tk
    from tkinter import ttk
    janela = tk.Tk()
    janela.title("Cobrinha • BFS e ciclo dinâmico")
    jogo = Jogo()
    t = 25
    placar = ttk.Label(janela, font=("Arial", 12, "bold"))
    placar.pack(pady=8)
    tela = tk.Canvas(janela, width=t*LADO, height=t*LADO, highlightthickness=0)
    tela.pack(padx=12)
    barra = ttk.Frame(janela)
    barra.pack(pady=10)
    mostrar = tk.BooleanVar(value=True)
    numeros = tk.BooleanVar(value=False)
    velocidade = tk.StringVar(value="10")
    pausado = False
    casas = []
    for x, y in CASAS:
        casas.append(tela.create_rectangle(x*t, y*t, (x+1)*t, (y+1)*t, outline=""))
    textos = [tela.create_text(x*t+t/2, y*t+t/2, font=("Arial", 9, "bold")) for x,y in CASAS]
    fundo = ["#e8ece8" if (x+y)%2 else "#f4f6f4" for x, y in CASAS]
    anterior = [None]*TOTAL

    def desenhar():
        cores = fundo.copy()
        if jogo.maca is not None:
            if mostrar.get():
                for casa in jogo.rota[1:jogo.rota.index(jogo.maca)]:
                    cores[casa] = "#afdafa"
            cores[jogo.maca] = "#f04444"
        for i, casa in enumerate(jogo.cobra):
            f = i / (len(jogo.cobra)-1)
            cores[casa] = f"#{int(70-25*f):02x}{int(225-65*f):02x}{int(95-30*f):02x}"
        dist = bfs(jogo.rota, jogo.maca, True) if numeros.get() and jogo.maca is not None else {}
        for i, texto in enumerate(textos):
            tela.itemconfigure(texto, text=dist.get(i, ""), fill="white" if i == jogo.maca else "#263326")
        for i, cor in enumerate(cores):
            if anterior[i] != cor:
                tela.itemconfigure(casas[i], fill=cor, outline="" if i in jogo.cobra else "#d5dcd5")
                x, y = CASAS[i]
                margem = 3 if i == jogo.maca else 0
                tela.coords(casas[i], x*t+margem, y*t+margem, (x+1)*t-margem, (y+1)*t-margem)
                anterior[i] = cor
        fim = "Você venceu!   " if jogo.maca is None else ""
        placar.config(text=f"{fim}Maçãs {len(jogo.cobra)-3}/{TOTAL-3}    Movimentos {jogo.movimentos}")

    def pausa():
        nonlocal pausado
        pausado = not pausado
        botao.config(text="Continuar" if pausado else "Pausar")

    def reiniciar():
        nonlocal jogo
        jogo = Jogo()
        if pausado:
            pausa()
        desenhar()

    def atualizar():
        ritmo = int(velocidade.get())
        if not pausado and jogo.maca is not None:
            for _ in range(max(1, ritmo // 50)):
                jogo.avancar()
            desenhar()
        janela.after(max(20, 1000//ritmo), atualizar)

    botao = ttk.Button(barra, text="Pausar", command=pausa)
    botao.pack(side="left")
    ttk.Button(barra, text="Reiniciar", command=reiniciar).pack(side="left")
    ttk.Checkbutton(barra, text="Ver rota", variable=mostrar, command=desenhar).pack(side="left")
    ttk.Checkbutton(barra, text="Números BFS", variable=numeros, command=desenhar).pack(side="left")
    ttk.Combobox(barra, width=5, textvariable=velocidade, state="readonly",
                 values=(1, 5, 10, 25, 50, 200, 1000, 5000)).pack(side="left")
    ttk.Label(barra, text=" passos/s").pack(side="left")
    desenhar()
    janela.after(100, atualizar)
    janela.mainloop()


if __name__ == "__main__":
    iniciar()
