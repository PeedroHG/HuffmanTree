import heapq

class HuffmanNode:
    
    def __init__(self, simbolo=None, frequencia=0, esquerda=None, direita=None):
        self.simbolo = simbolo
        self.frequencia = frequencia
        self.esquerda = esquerda
        self.direita = direita

    def __lt__(self, outro_no):
        return self.frequencia < outro_no.frequencia


# Constri a Árvore de Huffman a partir de um mapa de frequência
# Retorna o nó raiz da árvore
def construir_arvore_huffman(mapa_frequencia):

    # Cria uma fila de HuffmanNodes
    fila_prioridade = []
    for simbolo, freq in mapa_frequencia.items():

        novo_no = HuffmanNode(simbolo=simbolo, frequencia=freq)

        fila_prioridade.append(novo_no)
    
    # Transforma a fila em uma heap de prioridade 
    heapq.heapify(fila_prioridade)
    
    # Construir a árvore
    while len(fila_prioridade) > 1:
         
        no_esquerda = heapq.heappop(fila_prioridade)
        no_direita = heapq.heappop(fila_prioridade)
        
        # Criar um novo nó interno com a soma das frequências
        soma_frequencia = no_esquerda.frequencia + no_direita.frequencia
        no_interno = HuffmanNode(frequencia=soma_frequencia, esquerda=no_esquerda, direita=no_direita)
        
        # Adiciona o novo nó interno de volta à fila
        heapq.heappush(fila_prioridade, no_interno)

    # O ultimo nó que sobra (maior frequencia) é a raiz
    return fila_prioridade[0] if fila_prioridade else None

# Função para gerar códigos de Huffman
# Retorna um dicionário (mapa de códigos)
def gerar_codigos_huffman(no_raiz): 
    mapa_de_codigos = {}
    
    # Função recursiva para percorrer a árvore
    def _percorrer_arvore(no_atual, codigo_atual):

        # Caso chega no fim da árvore
        if no_atual is None:
            return

        # Caso seja um nó folha 
        if no_atual.simbolo is not None:
            # Salvamos o código acumulado para este símbolo
            mapa_de_codigos[no_atual.simbolo] = codigo_atual
            # Se for um código vazio (árvore com um único nó), define como '0'
            if codigo_atual == "":
                mapa_de_codigos[no_atual.simbolo] = "0"
            return

        # Caso seja um nó interno
        _percorrer_arvore(no_atual.esquerda, codigo_atual + "0")
        _percorrer_arvore(no_atual.direita, codigo_atual + "1")

    _percorrer_arvore(no_raiz, "")
    
    return mapa_de_codigos