"""Execute python testar.py para testar as sementes 0 a 39, sem tela."""
from main import Jogo, VIZINHOS, TOTAL
from statistics import mean


def simular(semente):
    jogo = Jogo(semente)
    ocupadas = set(jogo.cobra)
    etapas = [0]*4
    distancia = 0
    while jogo.maca is not None:
        replanejou = not jogo.ate_replanejar
        antes = jogo.cobra[0]
        cauda = jogo.cobra[-1]
        alvo = jogo.maca
        etapas[(len(ocupadas)-3)//100] += 1
        jogo.avancar()
        if replanejou:
            r = jogo.rota
            assert r[0] == jogo.cobra[0] and r[-1] == jogo.cobra[-1]
            assert len(set(r)) == len(r) == TOTAL-len(jogo.cobra)+2
            assert set(r[1:-1]).isdisjoint(jogo.cobra)
            assert all(b in VIZINHOS[a] for a, b in zip(r, r[1:]))
        nova = jogo.cobra[0]
        assert nova in VIZINHOS[antes] and nova not in ocupadas
        ocupadas.add(nova)
        if nova == alvo:
            distancia = 0
        else:
            ocupadas.remove(cauda)
            restante = jogo.rota.index(alvo)
            assert not distancia or restante < distancia
            distancia = restante
        assert len(ocupadas) == len(jogo.cobra)
    assert len(set(jogo.cobra)) == TOTAL
    return etapas


if __name__ == "__main__":
    resultados = []
    for s in range(40):
        etapas = simular(s)
        print(s, *etapas, sum(etapas), flush=True)
        resultados.append(sum(etapas))
    print("Média de movimentos", mean(resultados))
