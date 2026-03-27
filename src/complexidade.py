class GrafoFluxoControle:
    def __init__(self):
        self.vertices = set()
        self.arestas = []

    def adicionar_aresta(self, origem, destino):
        self.vertices.add(origem)
        self.vertices.add(destino)
        self.arestas.append((origem, destino))

    def numero_vertices(self):
        return len(self.vertices)

    def numero_arestas(self):
        return len(self.arestas)

    def complexidade_ciclomatica(self, componentes_conectados=1):
        # Fórmula: M = E - N + 2P
        # E = número de arestas
        # N = número de vértices
        # P = número de componentes conectados
        e = self.numero_arestas()
        n = self.numero_vertices()
        p = componentes_conectados
        return e - n + 2 * p

    def exibir_arestas(self):
        print("Arestas do grafo:")
        for origem, destino in self.arestas:
            print(f"{origem} -> {destino}")


def calcular(num1, num2, operacao):
    if operacao == "SOMA":
        return num1 + num2

    elif operacao == "SUBTRACAO":
        return num1 - num2

    elif operacao == "MULTIPLICACAO":
        return num1 * num2

    elif operacao == "DIVISAO":
        if num2 != 0:
            return num1 / num2
        else:
            return "Erro: divisão por zero não é permitida."

    else:
        return "Erro: operação inválida."


def construir_grafo_calculadora():
    grafo = GrafoFluxoControle()

    # Nós do fluxo
    # 1 = início
    # 2 = ler num1
    # 3 = ler num2
    # 4 = ler operação
    # 5 = operacao == SOMA?
    # 6 = resultado soma
    # 7 = operacao == SUBTRACAO?
    # 8 = resultado subtração
    # 9 = operacao == MULTIPLICACAO?
    # 10 = resultado multiplicação
    # 11 = operacao == DIVISAO?
    # 12 = num2 != 0?
    # 13 = resultado divisão
    # 14 = erro divisão por zero
    # 15 = erro operação inválida
    # 16 = fim

    grafo.adicionar_aresta(1, 2)
    grafo.adicionar_aresta(2, 3)
    grafo.adicionar_aresta(3, 4)
    grafo.adicionar_aresta(4, 5)

    grafo.adicionar_aresta(5, 6)   # SIM: SOMA
    grafo.adicionar_aresta(5, 7)   # NÃO

    grafo.adicionar_aresta(6, 16)

    grafo.adicionar_aresta(7, 8)   # SIM: SUBTRACAO
    grafo.adicionar_aresta(7, 9)   # NÃO

    grafo.adicionar_aresta(8, 16)

    grafo.adicionar_aresta(9, 10)  # SIM: MULTIPLICACAO
    grafo.adicionar_aresta(9, 11)  # NÃO

    grafo.adicionar_aresta(10, 16)

    grafo.adicionar_aresta(11, 12) # SIM: DIVISAO
    grafo.adicionar_aresta(11, 15) # NÃO

    grafo.adicionar_aresta(12, 13) # SIM: num2 != 0
    grafo.adicionar_aresta(12, 14) # NÃO

    grafo.adicionar_aresta(13, 16)
    grafo.adicionar_aresta(14, 16)
    grafo.adicionar_aresta(15, 16)

    return grafo


def main():
    # Parte 1: execução da calculadora
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    operacao = input("Escolha a operação (SOMA, SUBTRACAO, MULTIPLICACAO, DIVISAO): ").upper()

    resultado = calcular(num1, num2, operacao)
    print("Resultado:", resultado)

    # Parte 2: construção e exibição do grafo
    grafo = construir_grafo_calculadora()
    print("\n--- Grafo de Fluxo de Controle ---")
    grafo.exibir_arestas()

    # Parte 3: cálculo da complexidade ciclomática
    complexidade = grafo.complexidade_ciclomatica()
    print("\n--- Métricas ---")
    print("Número de vértices (N):", grafo.numero_vertices())
    print("Número de arestas (E):", grafo.numero_arestas())
    print("Complexidade ciclomática (M):", complexidade)


if __name__ == "__main__":
    main()