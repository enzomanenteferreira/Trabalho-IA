import heapq  # Módulo para filas de prioridade (min heap)
from collections import deque  # Módulo para filas FIFO (usado no BFS)

# ------------------------------------------------------------------------------
# Função: a_star
# Descrição: Implementa o algoritmo A* para encontrar o caminho mais curto.
# Pré-condição: 
#   - grafo representado como dicionário de adjacência com pesos
#   - heurísticas fornecidas como dicionário
#   - nós de início e fim definidos
# Pós-condição: 
#   - retorna caminho ótimo e custo total, ou (None, None) se não encontrado
# ------------------------------------------------------------------------------
def a_star(graph, start, end, heuristics, wire_length=None):
    print("Início da execução")
    open_list = []  # Lista de nós a serem explorados, ordenada por f(n)
    heapq.heappush(open_list, (heuristics.get(start, float('inf')), start))

    g_scores = {start: 0}  # Custo acumulado do início até cada nó
    came_from = {}  # Dicionário para reconstruir o caminho
    iterations = 1
    explored_nodes = 0  # Medida de desempenho

    while open_list:
        print(f"\nIteração {iterations}:")
        iterations += 1
        current_f, current_node = heapq.heappop(open_list)  # Nó com menor f(n)

        # Impressão do estado atual da fila de prioridade (open_list)
        if open_list:
            lista_str = " ".join(
                f"({node}: {g_scores[node]} + {heuristics.get(node, float('inf'))} = {g_scores[node] + heuristics.get(node, float('inf'))})"
                for _, node in open_list
            )
        else:
            lista_str = "(vazia)"
        print("Lista:", lista_str)
        print("Medida de desempenho (nós explorados):", explored_nodes)

        # Verificação do fio
        if wire_length is not None:
            restante = wire_length - g_scores[current_node]
            print("Fio restante:", restante)
            if g_scores[current_node] > wire_length:
                print("Fio excedido – Caminho descartado")
                continue

        # Caso o nó atual seja o destino, reconstrói o caminho
        if current_node == end:
            path = [end]
            while current_node in came_from:
                current_node = came_from[current_node]
                path.append(current_node)
            path.reverse()
            print("Fim da execução")
            print("Distância:", g_scores[end])
            print("Caminho:", " – ".join(path))
            print("Medida de desempenho (nós explorados):", explored_nodes)
            return path, g_scores[end]

        explored_nodes += 1  # Incrementa o contador de nós visitados

        # Para cada vizinho do nó atual, verifica se o caminho é melhor
        for neighbor, cost in graph.get(current_node, []):
            tentative_g = g_scores[current_node] + cost
            if neighbor not in g_scores or tentative_g < g_scores[neighbor]:
                g_scores[neighbor] = tentative_g
                f_score = tentative_g + heuristics.get(neighbor, float('inf'))
                heapq.heappush(open_list, (f_score, neighbor))
                came_from[neighbor] = current_node

    print("Nenhum caminho encontrado!")
    return None, None


# ------------------------------------------------------------------------------
# Função: bfs
# Descrição: Implementa a busca em largura (Breadth-First Search), sem pesos.
# Pré-condição:
#   - grafo representado como dicionário
#   - nós de início e fim definidos
# Pós-condição:
#   - retorna caminho e número de passos, ou (None, None) se não encontrado
# ------------------------------------------------------------------------------
def bfs(graph, start, end):
    print("Início da execução")
    queue = deque([(start, [start])])  # Fila com tuplas (nó, caminho atual)
    visited = set([start])  # Conjunto de nós visitados
    iterations = 1
    explored_nodes = 0

    while queue:
        print(f"\nIteração {iterations}:")
        iterations += 1

        # Exibe estado atual da fila
        if queue:
            fila_preview = " ".join(f"({n}: dist)" for n, _ in queue)
            print("Lista:", fila_preview)
        else:
            print("Lista: (vazia)")
        print("Medida de desempenho (nós explorados):", explored_nodes)

        current_node, path = queue.popleft()  # Remove o primeiro da fila

        if current_node == end:
            print("Fim da execução")
            print("Distância (número de passos):", len(path) - 1)
            print("Caminho:", " – ".join(path))
            print("Medida de desempenho (nós explorados):", explored_nodes)
            return path, len(path) - 1

        explored_nodes += 1

        for neighbor, _ in graph.get(current_node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    print("Nenhum caminho encontrado!")
    return None, None



# ------------------------------------------------------------------------------
# Função: load_graph
# Descrição: Lê um arquivo de texto e constrói o grafo, heurísticas e pontos.
# Pré-condição:
#   - Arquivo com estrutura especificada: ponto_inicial, ponto_final, pode_ir, h
# Pós-condição:
#   - retorna grafo, heurísticas, nó inicial e nó final
# ------------------------------------------------------------------------------
def load_graph(file_path):
    graph = {}
    heur_triplets = []
    start = end = None
    directed = True

    with open(file_path, 'r', encoding='utf-8') as f:
        for raw in f:
            line = raw.split('%', 1)[0].strip()  # Remove comentários
            if not line:
                continue

            if line.startswith('ponto_inicial('):
                start = line[line.find('(')+1 : line.find(')')].strip()

            elif line.startswith('ponto_final('):
                end = line[line.find('(')+1 : line.find(')')].strip()

            elif line.startswith('orientado('):
                val = line[line.find('(')+1 : line.find(')')].strip().lower()
                directed = (val == 's')

            elif line.startswith('pode_ir('):
                inside = line[line.find('(')+1 : line.find(')')]
                a, b, c = [t.strip() for t in inside.split(',')]
                c = int(c)
                graph.setdefault(a, []).append((b, c))
                if not directed:
                    graph.setdefault(b, []).append((a, c))

            elif line.startswith('h('):
                inside = line[line.find('(')+1 : line.find(')')]
                a, b, hv = [t.strip() for t in inside.split(',')]
                heur_triplets.append((a, b, int(hv)))

    if start is None or end is None:
        raise ValueError("Arquivo inválido: ponto_inicial ou ponto_final não encontrados.")

    heuristics = {a: hv for (a, b, hv) in heur_triplets if b == end}
    heuristics.setdefault(end, 0)

    for u, adj in list(graph.items()):
        for v, _ in adj:
            graph.setdefault(v, graph.get(v, []))

    return graph, heuristics, start, end



# ------------------------------------------------------------------------------
# Função: run
# Descrição: Interage com o usuário para executar o algoritmo selecionado
# Pré-condição:
#   - Nenhuma entrada especial além do nome de arquivo .txt
# Pós-condição:
#   - Executa A*, A* com fio ou BFS, exibindo os resultados
# ------------------------------------------------------------------------------
def run():
    file_path = input("Digite o nome do arquivo (ex: teste.txt): ").strip()
    try:
        graph, heuristics, start, end = load_graph(file_path)
    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")
        return
    except ValueError as ve:
        print("Erro ao carregar o grafo:", ve)
        return

    print("\nEscolha o algoritmo:")
    print("1 - A*")
    print("2 - BFS (pior caso)")
    print("3 - A* com limite de fio")
    option = input("Opção: ").strip()

    if option == '1':
        a_star(graph, start, end, heuristics)
    elif option == '2':
        bfs(graph, start, end)
    elif option == '3':
        try:
            length = int(input("Qual o comprimento do fio? "))
            a_star(graph, start, end, heuristics, wire_length=length)
        except ValueError:
            print("Valor inválido para o comprimento do fio.")
    else:
        print("Opção inválida.")

run()