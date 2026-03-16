import random
import time

# função para gerar clientes
def gerar_clientes():
    c = random.randint(0, 100000)
    clientes = []

    for i in range(c):
        lista_cliente = []
        clientes.append(lista_cliente)

    return clientes


# função para gerar transações
def gerar_transacoes(clientes):
    for cliente in clientes:
        t = random.randint(0, 1000)

        for i in range(t):
            v = round(random.uniform(0.00, 20000.00), 2)
            cliente.append(v)

    return clientes


# função para analisar transações
def analisar_transacoes(clientes):
    clientes_validos = []
    contadores = []

    for cliente in clientes:
        transacoes_validas = []
        contador = 0

        for valor in cliente:

            if valor <= 0:
                continue

            if valor > 10000:
                print(f"Fraude detectada no cliente! Sistema interrompido por segurança. Valor encontrado: R$ {valor}")
                break

            transacoes_validas.append(valor)
            contador += 1

        clientes_validos.append(transacoes_validas)
        contadores.append(contador)

    return clientes_validos, contadores


# função para imprimir transações
def imprimir_transacoes(clientes_validos, contadores, tempo_total):
    for i in range(len(clientes_validos)):
        print(f"\nCliente {i+1}")
        print(f"Transações válidas: {clientes_validos[i]}")
        print(f"Quantidade de transações válidas: {contadores[i]}")

    print(f"\nTempo total de execução: {tempo_total:.4f} segundos")


def main():
    inicio = time.perf_counter()

    clientes = gerar_clientes()
    clientes = gerar_transacoes(clientes)
    clientes_validos, contadores = analisar_transacoes(clientes)

    fim = time.perf_counter()
    tempo_total = fim - inicio

    imprimir_transacoes(clientes_validos, contadores, tempo_total)


main()