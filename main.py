from file_handler import ler_textos_de_entrada, escrever_arquivo_saida, limpar_arquivo_saida
from text_processor import tokenizar_texto, calcular_frequencia, comprimir_texto
from huffman_tree import construir_arvore_huffman, gerar_codigos_huffman

def main():
    textos_lidos = ler_textos_de_entrada()
    
    if not textos_lidos:
        print("Nenhum texto foi lido. Verifique o 'data/input.dat'.")
        return

    print("--- Processamento Completo (Até Geração de Códigos) ---")
    
    textos_tokenizados = []
    frequencias_textos = []
    arvores_huffman = []
    mapas_de_codigos_textos = []
    textos_comprimidos = []

    for i, texto in enumerate(textos_lidos):       
        print(f"\n--- Processando Texto {i+1} ---")

        # Passo 1: Tokenizar
        tokens = tokenizar_texto(texto)
        textos_tokenizados.append(tokens)
        print(f"[Tokens]: {tokens}")
        
        # Passo 2: Calcular Frequência
        frequencias = calcular_frequencia(tokens)
        frequencias_textos.append(frequencias)
        print(f"[Frequências]: {frequencias}")
        
        # Passo 3: Construir a Árvore
        arvore_raiz = construir_arvore_huffman(frequencias)
        arvores_huffman.append(arvore_raiz)
        
        # Passo 4: Gerar Mapa de Códigos
        mapa_de_codigos = gerar_codigos_huffman(arvore_raiz)
        mapas_de_codigos_textos.append(mapa_de_codigos)
        print(f"[Mapa de Códigos]: {list(mapa_de_codigos.items())[:5]}")

        # Passo 5: Comprimir o texto
        string_comprimida = comprimir_texto(tokens, mapa_de_codigos)
        textos_comprimidos.append(string_comprimida)
        print(f"[Texto Comprimido]: {textos_comprimidos}")

        # Passo 6: Escrever no arquivo de saída
        escrever_arquivo_saida(mapa_de_codigos, string_comprimida)
if __name__ == "__main__":
    main()