import time

# OBS: o "pass" pode ser retirado se houver algo dentro da função. Pois ele serve pra não dar erro de sintaxe

# Pequeno timer pra indicar carregamento e facilitar a leitura das ocorrencias.
def contador(t):
    while t > 0:
        time.sleep(1)
        t -= 1

def criar_grafo():
    """
    Retorna um novo grafo vazio. (V1, V2)
    Passos:
    1. Criar um dicionário vazio: {}
    2. Retornar o dicionário (representa o grafo)
    """
    # como seria, exemplo: {"V1": ["V1", "V2"]}
    grafo_vazio = {}
    print("\nCriando um novo grafo...\n")
    contador(2)
    return grafo_vazio
    pass


def inserir_vertice(grafo, vertice):
    """
    Insere um vértice no grafo, sem arestas iniciais.
    Passos:
    1. Verificar se 'vertice' já é chave em grafo.
    2. Se não for, criar entrada grafo[vertice] = []
    3. Se já existir, não fazer nada (ou avisar)
    """
    if vertice in grafo:
        print("Já existe esse vértice!")
        contador(2)
    else:
        grafo[vertice] = []
        print(f"\nInserindo o vértice {vertice}...\n")
        contador(2)

    return grafo

def inserir_aresta(grafo, origem, destino, nao_direcionado):
    """
    Adiciona aresta entre origem e destino.
    Passos:
    1. Garantir que 'origem' e 'destino' existam no grafo (inserir se necessário).
    2. adicionar destino como vizinho de origem (append).
    3. Se for Nâo Direcionado, também:
         - adicionar origem como vizinho de destino
    """
    if grafo:
        if not origem in grafo:
            grafo[origem] = []
            print("\nOrigem não existente... Criando um novo vértice...")
            contador(1)
        if not destino in grafo:
            grafo[destino] = []
            print("\nDestino não existente... Criando um novo vértice...")
            contador(1)

        grafo[origem].append([origem, destino])
        print(f"\nCriando uma nova aresta a partir de {origem} até {destino}...")
        contador(2)

        # Se ele não for direcional e não for um laço, adicionar origem como vizinho de destino
        if nao_direcionado and (origem != destino):
            grafo[destino].append([destino, origem])
            print("\nGrafo não direcional. Adicionando vizinho...\n")
            contador(2)
        return grafo
    else:
        print("Grafo não existente/vazio!")
    pass

def vizinhos(grafo, vertice):
    """
    Retorna a lista de vizinhos de 'vertice'.
    Passos:
    1. Se 'vertice' estiver em grafo, retornar grafo[vertice] (lista).
    2. Se não existir, retornar lista vazia ou sinalizar erro.
    """
    if grafo:
        lista_vertices = []
        if vertice in grafo:
            for vertice, arestas in grafo.items():
                for aresta in arestas:
                    if vertice in aresta[0]:
                        vizinho = aresta[1]
                        lista_vertices.append(vizinho)
                    
        else:
            # Se o vértice não existir
            print("Vértice não existente no grafo...")
            contador(1)
        
        return lista_vertices
    else:
        print("Grafo não existente!")
    pass

def listar_vizinhos(grafo, vertice):
    """
    Função semântica: imprimir/retornar os vizinhos de 'vertice'.
    Passos:
    1. Obter lista = vizinhos(grafo, vertice)
    2. Retornar/imprimir essa lista (ou informar que o vértice não existe)
    """
    lista_vertices = vizinhos(grafo, vertice)
    # Se ela retornar vazia
    if lista_vertices == []:
        print("Vértice não possui vizinhos...")

    print(f"{vertice} -> ", end="")
    for vizinho in lista_vertices:
        print(f"{vizinho}, ", end="")
    print("\n")
    contador(2)
    pass

def exibir_grafo(grafo):
    """
    Exibe o grafo em forma legível (lista de adjacência).
    Passos:
    1. Para cada vertice em ordem
         - imprimir: vertice -> vizinhos
    """
    if grafo:
        for vertice, arestas in grafo.items():
            print(f"{vertice} -> {arestas}")
    else:
        print("Grafo não existente!")
    print("\n")
    contador(2)

def remover_aresta(grafo, origem, destino, nao_direcionado=False):
    """
    Remove a aresta entre origem e destino.
    Passos:
    1. Verificar se 'origem' existe; se não, terminar.
    2. Se destino estiver em grafo[origem], remover essa ocorrência.
    3. Se for não direcionado, também:
         - verificar se 'destino' existe e remover 'origem' de grafo[destino] se presente.
    """
    if grafo:
        for vertice in grafo:
            if vertice in grafo:
                grafo[origem].remove([origem, destino])
                # Se não for direcionado, remover a aresta do destino tbm
                if nao_direcionado:
                    grafo[destino].remove([destino, origem])
                    print("Grafo Não direcionado, removendo do destino...")
                    contador(1)
            else:
                print("Origem não existe...")
                contador(1)
            return grafo
    else:
        print("Grafo não existente!")

def remover_vertice(grafo, vertice, nao_direcionado=True):
    """
    Remove um vértice e todas as arestas que o tocam.
    Passos:
    1. Verificar se 'vertice' existe em grafo; se não, terminar.
    2. Para cada outro vertice no grafo:
         - se 'vertice' estiver na lista de vizinhos, remover essa aresta.
    3. Remover o vertice do grafo
    4. Opcional: retornar confirmação/erro.
    """
    if grafo:
        if vertice in grafo:
            for v, arestas in grafo.items():
                # Remover arestas com o vertice
                for aresta in arestas:
                    if aresta[0] == vertice or aresta[1] == vertice:
                        grafo[v].remove(aresta)
        
            print("Removendo vértice...")
            grafo.pop(vertice)
            return grafo
        else:
            print("Vértice não existente...")
            contador(1)
    else:
        print("Grafo não existente/vazio!")



def existe_aresta(grafo, origem, destino):
    """
    Verifica se existe aresta direta origem -> destino.
    Passos:
    1. Verificar se 'origem' é chave no grafo.
    2. Retornar True se 'destino' estiver em grafo[origem], caso contrário False.
    """
    if grafo:
        # verificar se tem origem no grafo
        if origem in grafo:
            for arestas in grafo[origem]:
                if arestas[1] == destino:
                    print(arestas)
                    return True
            return False # <-- Retorno correto se a origem existe mas a aresta não!
        else:
            print("Origem não existente no grafo!")
            contador(1)
            return False
    else:
        print("Grafo não existente/vazio!")

def grau_vertices(grafo):
    """
    Calcula e retorna o grau (out, in, total) de cada vértice.
    Passos:
    1. Inicializar um dict de graus vazia
    2. Para cada vertice, colocar no dict uma estrutura com in, out e total zerado
    3. Para cada u em grafo:
         - out_degree[u] = tamanho de vizinhos
         - para cada v em grafo:
            - verificar se u está na lista de vizinho de v,
            - caso esteja, adicionar +1 para o grau de entrada de u
    4. Calcular o grau total somando entrada + saida
    5. Retornar uma estrutura contendo out,in,total por vértice (ex: dict de tuplas).
    """
    # OBS: n entendi pra que serve o TOTAL de grau de CADA VERTICE, não possui nenhuma correlação, mas tá ai

    if grafo:
        graus = {}
        # Pra cada vertice do grafo, 
        # iterar todos os vertices do grafo pra contar o numero de destinos que contem vertice
        for vertice in grafo:
            in_degree = 0
            out_degree = 0
            # Iterando sobre todas as arestas do grafo
            for v, arestas in grafo.items():    
                for aresta in arestas:
                    if aresta[1] == vertice:
                        in_degree += 1

            out_degree = len(grafo[vertice])
            total = in_degree + out_degree
            array_resultados = [in_degree, out_degree, total]
            # {v1: [in_degree, out_degree, total]}
            graus[vertice] = []
            graus[vertice].append(array_resultados)

        return graus
    else:
        print("Grafo não existente/vazio!")

def percurso_valido(grafo, caminho):
    """
    Verifica se uma sequência específica de vértices (caminho) é válida:
    i.e., se existem arestas consecutivas entre os nós do caminho.
    Passos:
    1. Se caminho tiver tamanho < 2, retornar True (trivial).
    2. Para i de 0 até len(caminho)-2:
         - origem = caminho[i], destino = caminho[i+1]
         - se não existe_aresta(grafo, origem, destino): retornar False
    3. Se todas as arestas existirem, retornar True.
    """
    if grafo:
        for i in range(len(caminho)-1):
            origem = caminho[i]
            destino = caminho[i + 1]
            if existe_aresta(grafo, origem, destino) == False:
                return False

        return True

        # for proximo in caminho:
        #     caminho_possivel = False
        #     # É a primeira instancia ent n tem nada msm
        #     if caminho_atual != "":
        #         for aresta in grafo[caminho_atual]:
        #             if aresta[1] == proximo:
        #                 # Caminho entre o atual e o caminho proximo é possivel
        #                 # print(f"Caminho atual: {caminho_atual}; Caminho proximo: {proximo}")
        #                 caminho_atual = proximo
        #                 caminho_possivel = True
        #             else:
        #                 # Se não existir nenhum caminho entre o atual e o proximo das arestas do vertice
        #                 if caminho_possivel == False:
        #                     print("Não existe nenhum possivel caminho de acordo com o percurso...")
        #                     contador(2)
        #                     return False
        #     else:
        #         caminho_atual = proximo
        #             # Chegou no final, o percurso é válido
        # if proximo == caminho[-1]:
        #     return True
            
    else:
        print("Grafo não existente/vazio!")

def busca_largura(vertice_inicial, grafo):
    fila = []
    # 1. Inserir o vértice inicial na fila
    fila.append(vertice_inicial)

    # 2. Iniciar a lista de visitados vazia
    visitados = []
    # 3. Enquanto a fila não estiver vazia:
    while(len(fila) > 0):
        # a. Retirar o primeiro vértice da fila
        temp = fila[0]
        visitados.append(fila[0])
        # b. Marcar vértice como visitado
        del fila[0]
        # c. Obter os vizinhos do vértice
        if temp in grafo:
            # d. Para cada vizinho:
            for aresta in grafo[temp]:
                vizinho = aresta[1]
                # i. Verificar se o vizinho não está na fila
                # ii. Verificar se o vizinho já não foi visitado
                if (not vizinho in fila) and (not vizinho in visitados):
                    # iii. Adicionar o vizinho na Fila
                    fila.append(vizinho)
    # 4. Retornar Visitados
    return visitados

# ------------------------------ Menor Caminho BFS --------------

def retornar_caminho_bfs(vertice_destino, pais):
    # Percorre ao contrário, do destino até o onde o pai se torna none (inicial)
    caminho = []
    temp = vertice_destino

    while temp != None:
        caminho.append(temp)
        temp = pais[temp]

    caminho.reverse()
    return caminho

def menor_caminho_bfs(vertice_inicial, vertice_destino, grafo):
    fila = []
    pais = {}
    pais[vertice_inicial] = None # O vértice inicial não tem pai
    # 1. Inserir o vértice inicial na fila
    fila.append(vertice_inicial)
    # 2. Iniciar a lista de visitados vazia
    visitados = []
    # 3. Enquanto a fila não estiver vazia:
    while(len(fila) > 0):
        # a. Retirar o primeiro vértice da fila
        temp = fila[0]
        visitados.append(fila[0])

        if temp == vertice_destino:
            # Se encontrou o destino, retorna o caminho
            return retornar_caminho_bfs(vertice_destino, pais)

        # b. Marcar vértice como visitado
        del fila[0]
        # c. Obter os vizinhos do vértice
        if temp in grafo:
            # d. Para cada vizinho:
            for aresta in grafo[temp]:
                vizinho = aresta[1]
                # i. Verificar se o vizinho não está na fila
                # ii. Verificar se o vizinho já não foi visitado
                if (not vizinho in fila) and (not vizinho in visitados):
                    # iii. Adicionar o vizinho na Fila
                    fila.append(vizinho)
                    pais[vizinho] = temp

    # 4. Retornar nenhum caminho se não tiver encontrado
    return "Caminho não encontrado..."

def main():
    """
    Crie um menu onde seja possível escolher qual ação deseja realizar
    ex:
        1 - Mostrar o Grafo
        2 - inserir vertice
        3 - inserir aresta
        4 - remover vértice.
        ....
    """
    botao = 1
    nao_direcional = False
    while botao != 0:
        print(
            "\nMenu: \n"
            "0 - Sair \n"
            "1 - Criar o Grafo \n"
            "2 - Mostrar o grafo \n"
            "3 - Inserir vértice \n"
            "4 - Inserir aresta \n"  
            "5 - Remover vértice \n"
            "6 - Remover aresta \n"  
            "7 - Listar Vizinhos de um vértice\n"
            "8 - Existe aresta?\n"
            "9 - Grau de cada vértice\n"
            "10 - Validar Percurso\n"
            "11 - Busca em Largura (Passar por todos)\n"
            "12 - Busca em Largura (Pegar o menor caminho)"
        )
        botao = int(input("Insira um valor correspondente do menu: "))
        
        match botao:
            case 0:
                print("Saindo do programa...")
            case 1:
                # Direcionalidade do grafo
                escolha = int(input("O grafo será Direcional ou Não Direcional? (1 - Direcional, 2 - Não Direcional): "))
                nao_direcional = True if escolha == 2 else False
                novo_grafo = criar_grafo()
            case 2:
                exibir_grafo(novo_grafo)
            case 3:
                vertice = input("\nDigite um vértice(ex: V1, V2): ")
                novo_grafo = inserir_vertice(novo_grafo, vertice)
            case 4: 
                origem = input("\nDigite o vértice Origem: ")
                destino = input("\nDigite o vértice Destino: ")
                novo_grafo = inserir_aresta(novo_grafo, origem, destino, nao_direcional)
            case 5:
                vertice = input("\nDigite o vértice: ")
                novo_grafo = remover_vertice(novo_grafo, vertice, nao_direcional)
            case 6:
                origem = input("\nDigite o vértice Origem: ")
                destino = input("\nDigite o vértice Destino: ")
                novo_grafo = remover_aresta(novo_grafo, origem, destino, nao_direcional)
            case 7:
                vertice = input("Em qua vértice deseja listar? ")
                listar_vizinhos(novo_grafo, vertice)
            case 8:
                origem = input("\nDigite o vértice Origem: ")
                destino = input("\nDigite o vértice Destino: ")

                resposta = "Não existe" if existe_aresta(novo_grafo, origem, destino) == False else "Existe!"

                print(resposta + "\n")
                contador(2)
            case 9:
                graus = grau_vertices(novo_grafo)
                print(graus)
                for vertice in graus:
                    if nao_direcional:
                        # Pode ser qualquer valor in ou out que são iguais
                        print(f"Grau do vértice {vertice}: {vertice[1]}\n")
                    else:
                        print(f"Grau do vértice{vertice}: \nIn: {vertice[0]} \nOut: {vertice[1]}")
            case 10:
                tamanho = int(input("Qual o tamanho do percurso?: "))
                percurso = []
                for x in range(tamanho):
                    percurso.append(input(f"Vértice {x+1}: "))

                valido = percurso_valido(novo_grafo, percurso)
                if valido:
                    print("\nPercurso é válido!\n")
                    contador(2)
                else:
                    print("\nPercurso não é válido!\n")
                    contador(2)
            case 11:
                vertice_inicial = input("\nDigite o vértice inicial pra inicializar a busca: ")
                print(busca_largura(vertice_inicial, novo_grafo))
                contador(2)
            case 12:
                vertice_inicial = input("\nDigite o vértice inicial: ")
                vertice_destino = input("\nDigite o vértice destino: ")
                print(menor_caminho_bfs(vertice_inicial, vertice_destino, novo_grafo))
                contador(2)
            case _:
                print("Não há valor correspondente, tente novamente...")
        pass


if __name__ == "__main__":
    main()
