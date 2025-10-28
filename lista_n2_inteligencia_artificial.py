**Lista de Exercícios N2**

Tema: Grafos e Algoritmos de Busca (Dijkstra, A*, em-ordem, pré-ordem e pós-ordem)

Disciplina: Inteligência Artificial\
Ambiente: Google Colab\
Entrega: via repositório individual no GitHub

**Nome completo:** Tayellem Naara Dos Santos Mendonça \
**Matricula:*2402108*

**Parte A — Dijkstra (Caminho Mínimo em Grafos Ponderados Positivos)**

> Imagine que você está projetando um sistema de navegação para ambulâncias em uma cidade. Cada interseção é representada como um nó e cada rua como uma aresta ponderada com o tempo médio de deslocamento. 
Você precisa encontrar a rota mais rápida entre o hospital e o local de atendimento, garantindo que o caminho tenha custo mínimo e seja correto mesmo em grandes redes urbanas.

**Atividades**

- Implemente o algoritmo de Dijkstra, retornando o custo mínimo (dist) e os predecessores (parent).

- Crie uma função reconstruct_path(parent, target) que reconstrua o trajeto.

Teste o algoritmo em um grafo de exemplo.

**Explique (Questões Discursivas):**

1. Por que Dijkstra exige arestas não negativas?\
*Pesos negativos podem gerar ciclos infinitos ou pode chegar ao fim se o gráfico contiver arestas negativas, mas nenhum ciclo negativo; mas, pode dar resultados errados.*

2. Qual a complexidade do algoritmo com lista de adjacência e heapq?\
*São utilizadas juntas, a lista de adjacência representa o grafo e
a heapq gerencia a ordem de visita dos vértices pelo menor custo.
Permitindo que o Dijkstra rode com eficiência O(E log V).*

💡 Dica: Compare seu resultado com um mapa simples — se mudar o peso de uma rua, a rota muda?
"""

import heapq
import random

def dijkstra(grafo, inicio):

    custo_minimo = {vertice: float('inf') for vertice in grafo}
    custo_minimo[inicio] = 0

    veio_de = {}

    fila_prioridade = [(0, inicio)]

    while fila_prioridade:
        custo_atual, vertice_atual = heapq.heappop(fila_prioridade)
        if custo_atual > custo_minimo[vertice_atual]:
            continue

        for vizinho, peso in grafo.get(vertice_atual, {}).items():

            custo_tentativo = custo_atual + peso

            if custo_tentativo < custo_minimo[vizinho]:
                custo_minimo[vizinho] = custo_tentativo
                veio_de[vizinho] = vertice_atual

                heapq.heappush(fila_prioridade, (custo_tentativo, vizinho))

    return custo_minimo, veio_de

def reconstruir_caminho(veio_de, destino):

    caminho = []
    atual = destino

    while atual is not None:
        caminho.insert(0, atual)
        atual = veio_de.get(atual)

    if len(caminho) == 1 and caminho[0] != destino:
         return []

    return caminho

if __name__ == "__main__":

    rede_urbana = {
        'A': {'B': 5, 'C': 1},      # Hospital
        'B': {'D': 3, 'E': 2},
        'C': {'E': 10, 'F': 1},
        'D': {'G': 5},
        'E': {'D': 1, 'G': 10},
        'F': {'G': 1},              # Rua rápida para o local de atendimento 'G'
        'G': {}                     # Local de atendimento final
    }

    HOSPITAL = 'A'
    ATENDIMENTO = 'G'

    print("Iniciando Dijkstra para encontrar a rota mais rápida...")
    custo_minimo, veio_de = dijkstra(rede_urbana, HOSPITAL)

    print("\n--- Resultados de Dijkstra ---")
    print(f"Custo Mínimo (dist) do Hospital ('{HOSPITAL}') para cada ponto:")

    print("\n| Nó | Custo Mínimo (minutos) |")
    print("|----|------------------------|")
    for no, custo in custo_minimo.items():
        print(f"| {no}  | {custo:<22} |")

    caminho_final = reconstruir_caminho(veio_de, ATENDIMENTO)

    print("\n--- Caminho Reconstruído ---")
    if caminho_final:
        custo = custo_minimo[ATENDIMENTO]
        print(f"Rota mais Rápida de '{HOSPITAL}' para '{ATENDIMENTO}': {' -> '.join(caminho_final)}")
        print(f"Tempo Total Necessário: {custo} minutos.")
    else:
        print(f"O local de atendimento ('{ATENDIMENTO}') é inacessível a partir do hospital.")



"""**Parte B — A-Star (Busca Informada com Heurística Admissível)**

> Agora, considere um robô autônomo que deve se deslocar por um labirinto 2D, evitando obstáculos e chegando ao destino no menor tempo possível.
Diferente do Dijkstra, o robô pode usar uma heurística (como a distância ao alvo) para priorizar rotas promissoras, economizando tempo de busca.

**Atividades**

1. Gere um grid 20x20 com ~15% de obstáculos aleatórios.

2. Implemente a função heuristic(a, b) (distância Manhattan).

3. Desenvolva o algoritmo a_star(grid, start, goal, h) e teste-o.

**Explique (Questões Discursivas):**

1. A* vs Dijkstra: qual expande menos nós? \
*Dijkstra é uma busca cega onde expande nós em todas as direções, sempre priorizando o menor custo já percorrido (g(n)), mas não sabe onde está o destino.
A* é uma busca informada usa uma heurística h(n), uma estimativa da distância restante até o objetivo. Isso faz o algoritmo focar a busca na direção do destino, evitando explorar caminhos desnecessários.
Sendo assim A* expande menos nós.*

2. Por que a heurística Manhattan é admissível nesse caso?\
*A Heurística de Manhattan é o limite inferior de custo em um grid ortogonal. Ela fornece uma estimativa otimista, que é o que o* A* precisa para ser eficiente e, ao mesmo tempo, garantir que ele nunca passe por um caminho "caro" pensando que ele é o melhor.*

💡 Cenário real: O A* é amplamente usado em robôs aspiradores, drones e jogos. Seu desafio é aplicar o mesmo raciocínio.
"""

import heapq
import random

def create_labirinto(linhas, colunas, percentual_obstaculo):

    labirinto = []
    for r in range(linhas):
        linha = []
        for c in range(colunas):
            if random.random() < percentual_obstaculo:
                linha.append(1)
            else:
                linha.append(0)
        labirinto.append(linha)


    inicio = (0, 0)
    destino = (linhas - 1, colunas - 1)

    # inicio e destino sem obstáculos
    labirinto[inicio[0]][inicio[1]] = 0
    labirinto[destino[0]][destino[1]] = 0

    return labirinto, inicio, destino

def distancia_manhattan(a, b):
    (x1, y1) = a
    (x2, y2) = b
    return abs(x1 - x2) + abs(y1 - y2)

def reconstruir_caminho(veio_de, atual):
    caminho_total = [atual]
    while atual in veio_de:
        atual = veio_de[atual]
        caminho_total.insert(0, atual)
    return caminho_total

def aestrela(labirinto, inicio, destino, h):
    linhas = len(labirinto)
    colunas = len(labirinto[0])

    # verifica os caminhos
    conjunto_aberto = []
    heapq.heappush(conjunto_aberto, (0, inicio))
    hash_aberto = {inicio}
    veio_de = {}

    # custo de g
    custo_g = {(r, c): float('inf') for r in range(linhas) for c in range(colunas)}
    custo_g[inicio] = 0
    # custo de f
    custo_f = {(r, c): float('inf') for r in range(linhas) for c in range(colunas)}
    custo_f[inicio] = h(inicio, destino)

    while conjunto_aberto:
        atual = heapq.heappop(conjunto_aberto)[1]
        hash_aberto.remove(atual)

        if atual == destino:
            return reconstruir_caminho(veio_de, atual)

        # Explorar
        movimentos_vizinhos = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for dr, dc in movimentos_vizinhos:
            vizinho = (atual[0] + dr, atual[1] + dc)
            nr, nc = vizinho

            if not (0 <= nr < linhas and 0 <= nc < colunas):
                continue
            if labirinto[nr][nc] == 1:
                continue

            custo_g_tentativa = custo_g[atual] + 1

            if custo_g_tentativa < custo_g[vizinho]:
                veio_de[vizinho] = atual
                custo_g[vizinho] = custo_g_tentativa
                custo_f[vizinho] = custo_g_tentativa + h(vizinho, destino)

                if vizinho not in hash_aberto:
                    heapq.heappush(conjunto_aberto, (custo_f[vizinho], vizinho))
                    hash_aberto.add(vizinho)
    return None

def print_labirinto(labirinto, inicio, destino, caminho=None):
    caminho_set = set(caminho) if caminho else set()

    print("-" * (len(labirinto[0]) * 2 + 1))

    for r, row in enumerate(labirinto):
        row_str = "|"
        for c, cell_val in enumerate(row):
            pos = (r, c)
            if pos == inicio:
                row_str += "I"
            elif pos == destino:
                row_str += "D"
            elif pos in caminho_set:
                row_str += "*"
            elif cell_val == 1:
                row_str += "#"
            else:
                row_str += "."
            row_str += " "
        print(row_str.strip() + "|")

    print("-" * (len(labirinto[0]) * 2 + 1))


if __name__ == "__main__":

    random.seed(42)

    LINHAS = 20
    COLUNAS = 20
    PERCENTUAL_OBSTACULO = 0.15

    labirinto, inicio, destino = create_labirinto(LINHAS, COLUNAS, PERCENTUAL_OBSTACULO)

    print(f"Labirinto [I=Início, D=Destino, #=Obstáculo]")
    print_labirinto(labirinto, inicio, destino)

    print("\nBuscando caminho")
    caminho = aestrela(labirinto, inicio, destino, distancia_manhattan)

    if caminho:
        print("Caminho encontrado!")
        print_labirinto(labirinto, inicio, destino, caminho)
        print(f"\nComprimento do caminho: {len(caminho) - 1} passos")
    else:
        print("Nenhum caminho encontrado. Tente um percentual de obstáculo menor.")



"""**Parte C — Árvores Binárias e Percursos (DFS em-ordem, pré-ordem e pós-ordem)**

> Você está desenvolvendo um sistema de recomendação que organiza produtos em uma árvore binária de busca (BST), conforme o preço. Cada nó é um produto e a travessia da árvore pode ser usada para: 1. Ordenar produtos (em-ordem); 2. Clonar a estrutura (pré-ordem); 3. Calcular totais ou liberar memória (pós-ordem);

**Atividades**

1. Crie uma BST com os valores: [50, 30, 70, 20, 40, 60, 80, 35, 45].

Implemente os percursos:

1. in_order(root)

2. pre_order(root)

3. post_order(root)

Teste se as saídas correspondem às travessias esperadas.

**Explique (Questões Discursivas):**

1. Em que situação cada tipo de percurso é mais indicado?\
*Em-Ordem: Para Ordenação.
Pré-Ordem: Para Estrutura (Construção/Clonagem).
Pós-Ordem: Para Limpeza ou Agregação (Deleção/Cálculo de baixo para cima).*

"""

import random

class NoArvore:
    """Representa um nó na Árvore Binária de Busca."""
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

def inserir(raiz, valor):
    """Insere um novo valor na BST."""
    if raiz is None:
        return NoArvore(valor)

    if valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, valor)
    else:
        raiz.direita = inserir(raiz.direita, valor)

    return raiz


def percorrer_em_ordem(raiz, resultado=None):

    if resultado is None:
        resultado = []

    if raiz:
        percorrer_em_ordem(raiz.esquerda, resultado)
        resultado.append(raiz.valor)
        percorrer_em_ordem(raiz.direita, resultado)

    return resultado

def percorrer_pre_ordem(raiz, resultado=None):

    if resultado is None:
        resultado = []

    if raiz:
        resultado.append(raiz.valor)
        percorrer_pre_ordem(raiz.esquerda, resultado)
        percorrer_pre_ordem(raiz.direita, resultado)

    return resultado

def percorrer_pos_ordem(raiz, resultado=None):

    if resultado is None:
        resultado = []

    if raiz:
        percorrer_pos_ordem(raiz.esquerda, resultado)
        percorrer_pos_ordem(raiz.direita, resultado)
        resultado.append(raiz.valor)

    return resultado

if __name__ == "__main__":

    VALORES_PRODUTOS = [50, 30, 70, 20, 40, 60, 80, 35, 45]

    raiz = None
    print(f"Inserindo valores na BST: {VALORES_PRODUTOS}")
    for valor in VALORES_PRODUTOS:
        raiz = inserir(raiz, valor)

    print("-" * 50)

    # 2. Percurso Em-Ordem (Esquerda -> Raiz -> Direita)
    caminho_em_ordem = percorrer_em_ordem(raiz)
    print("Percurso EM-ORDEM")
    print(f"   Resultado: {caminho_em_ordem}")
    # Verificação:
    assert caminho_em_ordem == sorted(VALORES_PRODUTOS), "ERRO: Em-Ordem não está correto!"

    print("-" * 50)

    # 3. Percurso Pré-Ordem (Raiz -> Esquerda -> Direita)
    caminho_pre_ordem = percorrer_pre_ordem(raiz)
    print("Percurso PRÉ-ORDEM")
    # A ordem esperada é definida pela inserção da BST
    esperado_pre_ordem = [50, 30, 20, 40, 35, 45, 70, 60, 80]
    print(f"   Resultado: {caminho_pre_ordem}")
    # Verificação:
    assert caminho_pre_ordem == esperado_pre_ordem, "ERRO: Pré-Ordem não está correto!"

    print("-" * 50)

    # 4. Percurso Pós-Ordem (Esquerda -> Direita -> Raiz)
    caminho_pos_ordem = percorrer_pos_ordem(raiz)
    print("Percurso PÓS-ORDEM")
    # A ordem esperada é definida pela estrutura da BST
    esperado_pos_ordem = [20, 35, 45, 40, 30, 60, 80, 70, 50]
    print(f"   Resultado: {caminho_pos_ordem}")
    # Verificação:
    assert caminho_pos_ordem == esperado_pos_ordem, "ERRO: Pós-Ordem não está correto!"

    print("-" * 50)
    print("Todos os percursos foram implementados e verificados com sucesso!")



"""**Parte D — Reflexões (Respostas Curtas)**

Responda de forma argumentativa (5–10 linhas cada):

1. Quando não é vantajoso usar A*, mesmo tendo uma heurística?\
O A* armazena todos os nós abertos e fechados na memória, o que pode ser impraticável para grafos gigantescos, resultando em alto consumo de memória. Em ambientes com restrição de memória, algoritmos mais simples, como a busca em largura (BFS) ou busca em profundidade (DFS), podem ser mais apropriados.

2. Diferencie corretude e otimalidade nos algoritmos estudados.
 corretude de um algoritmo garante que, para qualquer entrada válida, ele produzirá a resposta correta, conforme especificado pelo problema. No contexto de grafos: Um algoritmo para encontrar um caminho mínimo, como o Dijkstra, é considerado correto se, e somente se, o caminho retornado é de fato o caminho mais curto.
 A otimalidade de um algoritmo se refere à sua eficiência no uso de recursos computacionais, como tempo de execução e espaço de memória. A otimalidade de um algoritmo de grafos, como o de Dijkstra, é medida pela sua complexidade de tempo.
3. Dê um exemplo do mundo real onde cada tipo de percurso (em, pré, pós) é essencial.
Em um sistema que armazena datas de eventos ou reservas em uma BST (onde a chave é a data/hora), o Em-Ordem é essencial para listar os eventos em ordem cronológica exata.Detalhe PráticoSe você tem um evento às 10h (nó pai) e outros às 9h30 e 10h30 (filhos), o Em-Ordem garante que o percurso seja: 9h30 (esquerda) -> 10h00 (raiz) -> 10h30 (direita). Isso é fundamental para a exibição correta de qualquer calendário ou lista de agendamento.
O Pré-Ordem é usado para exibir a hierarquia de pastas e arquivos no formato de lista aninhada (o formato de árvore no seu computador).
Em sistemas que usam árvores complexas (como um cache ou índice de banco de dados) e precisam liberar memória eficientemente.

4. Como heurísticas inconsistentes podem afetar o resultado do A*?
Em casos extremos, o A* pode não encontrar o caminho mais curto. A inconsistência pode fazer com que o algoritmo descarte um caminho ótimo mais longo no início da busca, em favor de um caminho mais curto, mas subótimo, que parece promissor por causa de uma heurística inconsistente.
Também pode causar a reexpansão dos nós.

💬 Sugestão: use exemplos de mapas, jogos, sistemas de busca ou árvores sintáticas.

Insira suas respostas aqui
"""



"""**Entrega**

Crie um repositório público chamado ia-grafos-seu-nome.

Envie para o repositório o arquivo ia_grafos_buscas.ipynb.

Submeta o link do repositório no ambiente da disciplina **Portal Digital Fametro.**.

**Integridade Acadêmica**

1. O trabalho é individual.
2. Discussões conceituais são permitidas, mas o código deve ser inteiramente autoral.
3. Verificações de similaridade serão aplicadas a todas as submissões.
4. Busque e estude os algoritmos através de pesquisas na internet, livros, slides da disciplina.
"""

