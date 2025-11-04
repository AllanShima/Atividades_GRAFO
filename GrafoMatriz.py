def criar_grafo():
    """
    Cria e retorna uma matriz de adjacência vazia e uma lista de vértices.

    Passos:
    1. Criar uma lista vazia chamada matriz (para armazenar as conexões).
    2. Criar uma lista vazia chamada vertices (para armazenar os nomes dos vértices).
    3. Retornar (matriz, vertices).
    """

    matriz = []
    vertices = []
    return matriz, vertices

def inserir_vertice(matriz, vertices, vertice):
    """
    Adiciona um novo vértice ao grafo.

    Passos:
    1. Verificar se o vértice já existe em 'vertices'.
    2. Caso não exista:
        - Adicionar o vértice à lista 'vertices'.
        - Aumentar o tamanho da matriz:
            a) Para cada linha existente, adicionar um valor 0 no final (nova coluna).
            b) Adicionar uma nova linha com zeros do tamanho atualizado.
    """

    if vertice in vertices:
        print ("vertice ja existe")
        return
    vertices.append(vertice)

    for linha in matriz:
        linha.append(0)

    matriz.append([0] * len[vertices])
    print(f"Vertice {vertice} inserida com sucesso")




def inserir_aresta(matriz, vertices, origem, destino, nao_direcionado=False):
    """
    Adiciona uma aresta entre dois vértices.

    Passos:
    1. Garantir que 'origem' e 'destino' existam em 'vertices':
        - Se não existirem, chamar 'inserir_vertice' para adicioná-los.
    2. Localizar o índice da origem (i) e do destino (j).
    3. Marcar a conexão na matriz: matriz[i][j] = 1.
    4. Se nao_direcionado=True, também marcar a conexão inversa matriz[j][i] = 1.
    """
    if origem not in vertices:
        inserir_vertice(matriz, vertices, origem)
    if destino not in vertices:
        inserir_vertice(matriz, vertices, destino)

    i = matriz.index(origem)
    j = vertices.index(origem)

    matriz[i][j] = 1

    if nao_direcionado:
        matriz[i][j] = 1
    print (f"Aresta de {origem} para {destino} inserida")


def remover_vertice(matriz, vertices, vertice):
    """
    Remove um vértice e todas as arestas associadas.

    Passos:
    1. Verificar se o vértice existe em 'vertices'.
    2. Caso exista:
        - Descobrir o índice correspondente (usando vertices.index(vertice)).
        - Remover a linha da matriz na posição desse índice.
        - Remover a coluna (mesmo índice) de todas as outras linhas.
        - Remover o vértice da lista 'vertices'.
    """

    if vertice not in vertices:
        print("Vertice não encontrada")
        return

    idx = vertices.index(vertice)

    matriz.pop(idx)
    for linha in matriz:
        linha.pop(idx)
    vertices.pop(idx)

    print(f"Vertice {vertice} removida com sucesso")



def remover_aresta(matriz, vertices, origem, destino, nao_direcionado=False):
    """
    Remove uma aresta entre dois vértices.

    Passos:
    1. Verificar se ambos os vértices existem.
    2. Localizar os índices (i e j).
    3. Remover a aresta: matriz[i][j] = 0.
    4. Se nao_direcionado=True, também remover a inversa: matriz[j][i] = 0.
    """
    if origem not in vertices or destino not in vertices:
        print("Vertice invalida")
        return
    i = vertices.index(origem)
    j = vertices.index(destino)

    matriz [i][j] = 0
    if nao_direcionado:
        matriz [i][j] = 0
    print(f"Aresta de {origem} para {destino} removida")

def existe_aresta(matriz, vertices, origem, destino):
    """
    Verifica se existe uma aresta direta entre dois vértices.

    Passos:
    1. Verificar se ambos os vértices existem em 'vertices'.
    2. Obter os índices (i, j).
    3. Retornar True se matriz[i][j] == 1, caso contrário False.
    """
    if origem not in vertices or destino not in vertices:
        return False

    i = vertices.index(origem)
    j = vertices.index(destino)

    return matriz[i][j] == 1


def vizinhos(matriz, vertices, vertice):
    """
    Retorna a lista de vizinhos (vértices alcançáveis a partir de 'vertice').

    Passos:
    1. Verificar se 'vertice' existe em 'vertices'.
    2. Obter o índice 'i' correspondente.
    3. Criar uma lista de vizinhos vazia
    4. Para cada item da linha matriz[i], verificar se == 1
        - Adicionar o vértice correspondente na lista de vizinhos
    5. Retornar essa lista.
    """
    if vertice not in vertices:
        return []

    i = vertices.index(vertice)
    vizinho = []

    for j in range(len(vertices)):
        if matriz[i][j] == 1:
            vizinho.append(vertices[j])
    return vizinho

def grau_vertices(matriz, vertices):
    """
    Calcula o grau de entrada, saída e total de cada vértice.

    Passos:
    1. Criar um dicionário vazio 'graus'.
    2. Para cada vértice i:
        - Se o grafo for direcionado:
            - Grau de saída: somar os valores da linha i.
            - Grau de entrada: somar os valores da coluna i.
            - Grau total = entrada + saída.
        - Se não:
            - calcular apenas o grau de saida ou entrada
    3. Armazenar no dicionário no formato:
        graus[vértice] = {"saida": x, "entrada": y, "total": z} ou graus[vértice] = x.
    4. Retornar 'graus'.
    """
    graus = {}

    for i, v in enumerate(vertices):
        saida = sum(matriz[i])
        entrada = sum(linha[i] for linha in matriz)
        total = entrada + saida
        graus[v] = {"entrada": entrada, "saida": saida, "total": total}

    return graus


def percurso_valido(matriz, vertices, caminho):
    """
    Verifica se um percurso (sequência de vértices) é possível no grafo.

    Passos:
    1. Percorrer a lista 'caminho' de forma sequencial (de 0 até len-2).
    2. Para cada par consecutivo (u, v):
        - Verificar se existe_aresta(matriz, vertices, u, v) é True.
        - Se alguma não existir, retornar False.
    3. Se todas existirem, retornar True.
    """
    for i in range(len(caminho)- 1):
        if not existe_aresta(matriz, vertices, caminho[i], caminho[i+1]):
            return False
    return True


def listar_vizinhos(matriz, vertices, vertice):
    """
    Exibe (ou retorna) os vizinhos de um vértice.

    Passos:
    1. Verificar se o vértice existe.
    2. Chamar a função vizinhos() para obter a lista.
    3. Exibir a lista formatada (ex: print(f"Vizinhos de {v}: {lista}")).
    """

    if vertice not in vertices:
        print("Vertice invalido")
        return
    vzinho = vizinhos(matriz, vertices, vertice)
    if vzinho:
        print(f"Vizinho de {vertice}: {','.join(vzinho)}")
    else:
        print(f"{vertice} não possui vizinhos")

def exibir_grafo(matriz, vertices):
    """
    Exibe o grafo em formato de matriz de adjacência.

    Passos:
    1. Exibir cabeçalho com o nome dos vértices.
    2. Para cada linha i:
        - Mostrar o nome do vértice.
        - Mostrar os valores da linha (0 ou 1) separados por espaço.
    """
    if not vertices:
        print("Grafo vazio")
        return

    print("\n matriz de adjacencia: ")
    print(" " + " ".join(vertices))
    for i, v in enumerate(vertices):
        linha = " ".join(str(x) for x in matriz[i])
        print(f"{v} {linha}")
    print()


def main():
    matriz, vertices = criar_grafo()


    while True:
        print("\nMENU - GRAFO")
        print("1. Inserir vértice")
        print("2. Remover vértice")
        print("3. Inserir aresta")
        print("4. Remover aresta")
        print("5. Exibir grafo (matriz de adjacência)")
        print("6. Calcular grau dos vértices")
        print("7. Verificar se existe aresta entre dois vértices")
        print("8. Listar vizinhos de um vértice")
        print("9. Verificar se um percurso é possível")
        print("10. Sair")

        opcao = input("Escolha uma opção: ")
        match opcao:
            case "1":
                v = input("Digite um nome para a vertice: ").strip()
                inserir_vertice(matriz, vertices, v)
            case "2":
                v = input("Digite uma aresta para ser removida").strip()
                remover_vertice(matriz, vertices, v)
            case "3":
                o = input("digite uma vertice de origem: ").strip()
                d = input("digite uma vertice de destino: ").strip()
                nd = input("não é direcionado? (s/n): ").strip()
                inserir_aresta(matriz, vertices, o, d, nd)
            case "4":
                o = input("digite uma vertice de origem: ").strip()
                d = input("digite uma vertice de destino: ").strip()
                nd = input("não é direcionado? (s/n): ").strip()
                remover_aresta(matriz, vertices, o, d, nd)
            case "5":
                exibir_grafo(matriz, vertices)
            case "6":
                graus = grau_vertices(matriz, vertices)
                for v, info in graus.items():
                    if isinstance(info, dict):
                        print(f"{v} = vertices de saida: {info['saida']}\nvertices de entrada: {info['entrada']}\nvertices totais: {info['total']}")
                    else:
                        print(f"{v} = graus das vertices: {info}")
            case "7":
                o = input("insita a aresta de origem: ").strip()
                d = input("insira a aresta de destino: ").strip()
                existe = existe_aresta(matriz, vertices, o, d)
                print(f"aresta {o} => {d} {'existe' if existe else 'é inexitente'}")
            case "8":
                v = input("Verificar os vizinhos, cite os vertices: ").strip()
                listar_vizinhos(matriz, vertices, v)
            case "9":
                caminho = input("Digite o percuso separado. Ex(A B C): ").split()
                valido = percurso_valido(matriz, vertices, caminho)
                print("Percurso valido " if valido else "Percurso invalido")
            case "10":
                print("encerrando programa...")
                break
            case _:
                print("opção invalida filho ;-;| Coloque um numero de 1 a 10!")

if __name__ == "__main__":
    main()