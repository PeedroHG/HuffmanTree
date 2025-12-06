# Código de Huffman para Compressão de Texto

Este projeto é uma implementação do algoritmo de Huffman em Python.O programa comprime textos baseando-se na **frequência das palavras**e gera um output.



## ⚙️ Requisitos

* Python 3.x
* Um ambiente Linux para execução (desenvolvido e testado em Ubuntu via WSL)

O projeto utiliza apenas bibliotecas padrão do Python, sem dependências externas.

## 🚀 Como Executar

1.  (Opcional) Edite o arquivo `data/input.dat` para adicionar ou alterar os textos de entrada. Os textos devem ser separados por uma linha em branco.

2.  Execute o script principal:
    ```bash
    python3 main.py
    ```

3.  Verifique a saída:
    O programa processará todos os textos do `input.dat` e gerará um único arquivo `data/output.dat`, contendo:
    * O mapa de códigos (palavra -> código binário) para cada texto.
    * O texto comprimido correspondente.

## 📂 Estrutura do Projeto

* `main.py`: Script principal que orquestra todo o fluxo de compressão.
* `file_handler.py`: Módulo para ler o `data/input.dat` e escrever o `data/output.dat`.
* `text_processor.py`: Módulo para tokenizar os textos, calcular frequências e gerar a string comprimida.
* `huffman_tree.py`: Módulo com a lógica principal do algoritmo (definição do `HuffmanNode`, construção da árvore e geração dos códigos).
* `data/input.dat`: Arquivo de entrada com os textos de exemplo.