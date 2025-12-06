import re
from collections import Counter

# Recebe os textos e os separa em tokens fazendo os tratamentos necessários
def tokenizar_texto(texto):
    texto = texto.lower()
    
    # Encontra as palavras e remove os acentos
    palavras = re.findall(r'\b\w+\b', texto)
    
    return palavras

# Recebe uma lista de tokens e retorna um dicionário com a contagem de frequência
def calcular_frequencia(tokens):
    return Counter(tokens)


# Recebe uma lista de tokens e o mapa de códigos
# Retorna o texto comprimido em bits
def comprimir_texto(tokens, mapa_de_codigos):
    
    string_comprimida = "".join([mapa_de_codigos[token] for token in tokens])
    
    return string_comprimida