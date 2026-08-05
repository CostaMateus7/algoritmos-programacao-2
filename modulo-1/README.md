# Módulo 1 – Atividade

## Disciplina

**Algoritmos e Programação II**

## Objetivo

Desenvolver um programa em Python capaz de realizar a leitura de um arquivo de texto, substituir todas as vogais por símbolos predefinidos e gerar um novo arquivo contendo o texto codificado.

## Requisitos da atividade

O programa deve:

- Ler um arquivo de texto (`musica.txt`);
- Processar todo o conteúdo do arquivo;
- Substituir as vogais pelos seguintes símbolos:

| Vogal | Símbolo |
|:-----:|:-------:|
| a | ! |
| e | @ |
| i | # |
| o | $ |
| u | % |

- Solicitar ao usuário o nome do arquivo de saída;
- Salvar o texto codificado em um novo arquivo;
- Informar ao usuário que a conversão foi realizada com sucesso.

## Conceitos praticados

- Manipulação de arquivos
- Leitura de arquivos (`open`, `read`)
- Escrita de arquivos (`write`)
- Estruturas condicionais
- Laços de repetição
- Manipulação de strings

## Estrutura do diretório

```text
modulo-1/
│
├── README.md
├── main.py
├── musica.txt
└── arquivo_codificado.txt
```

> O nome do arquivo de saída pode variar de acordo com a entrada fornecida pelo usuário.

## Como executar

1. Coloque o arquivo `musica.txt` no mesmo diretório do programa.
2. Execute:

```bash
python3 main.py
```

3. Informe o nome do arquivo de saída quando solicitado.
4. O programa criará um novo arquivo contendo o texto codificado.

## Autor

Mateus Costa Santos