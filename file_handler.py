import os

# Lê o arquivo de entrada e separa os textos
# Retorna uma lista de textos
def ler_textos_de_entrada(caminho_arquivo="data/input.dat"):
    if not os.path.exists(caminho_arquivo):
        print(f"Erro: Arquivo não encontrado em {caminho_arquivo}")
        return []

    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        conteudo_completo = f.read()

    textos = conteudo_completo.strip().split('\n\n')
    
    return textos

def limpar_arquivo_saida(caminho_arquivo="data/output.dat"):
    os.makedirs(os.path.dirname(caminho_arquivo), exist_ok=True)

    with open(caminho_arquivo, 'w', encoding='utf-8') as f:
        pass 

# Escreve o resultado da compressão no output
def escrever_arquivo_saida(mapa_de_codigos, texto_comprimido, caminho_arquivo="data/output.dat"):

    os.makedirs(os.path.dirname(caminho_arquivo), exist_ok=True)

    with open(caminho_arquivo, 'a', encoding='utf-8') as f:
        # Escreve o mapa de códigos
        f.write("--- MAPA DE CODIGOS ---\n")
        for simbolo, codigo in mapa_de_codigos.items():
            f.write(f"{simbolo}:{codigo}\n")
        
        # Escreve o texto comprimido
        f.write("--- TEXTO COMPRIMIDO ---\n")
        f.write(f"{texto_comprimido}\n")
        f.write("--- FIM DO TEXTO ---\n\n")