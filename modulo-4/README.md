# Módulo 4 – Noções de Eficiência e Recursividade

> **Status:** ✅ Concluído  
> **Disciplina:** Algoritmos e Programação II  
> **Linguagem:** Python 3

## Descrição

Nesta atividade foi desenvolvido um programa em Python utilizando **recursividade** para calcular a soma dos números naturais até um número `N` informado pelo usuário.

A solução utiliza uma função recursiva que começa a contagem em `0` e incrementa progressivamente o contador até alcançar o valor informado pelo usuário. A cada chamada da função, o valor atual do contador é acrescentado à soma. :contentReference[oaicite:1]{index=1}

Como requisito da atividade, não foram utilizadas estruturas de repetição (`for` ou `while`).

## Objetivos da atividade

O programa desenvolvido é capaz de:

- Solicitar ao usuário um número inteiro e positivo;
- Validar se o número informado é positivo;
- Implementar uma função recursiva para realizar a soma;
- Percorrer os números de forma crescente, iniciando em `0`;
- Acumular os valores até alcançar o número `N`;
- Exibir o resultado da soma na tela.

## Funcionamento da recursividade

A função `calcular_numeros()` utiliza três parâmetros:

```python
calcular_numeros(n, cont=0, soma=0)
```

- `n`: número informado pelo usuário e que representa o limite da soma;
- `cont`: contador utilizado para percorrer os números de forma crescente;
- `soma`: variável responsável por acumular o resultado.

A cada chamada recursiva, o programa:

1. Adiciona o valor atual de `cont` à variável `soma`;
2. Incrementa `cont` em `1`;
3. Chama novamente a função;
4. Continua esse processo até que `cont` ultrapasse `n`.

Essa lógica pode ser representada, por exemplo, para `N = 5`:

```text
cont = 0 → soma = 0
    ↓
cont = 1 → soma = 1
    ↓
cont = 2 → soma = 3
    ↓
cont = 3 → soma = 6
    ↓
cont = 4 → soma = 10
    ↓
cont = 5 → soma = 15
    ↓
cont = 6 → encerra
```

Portanto:

```text
0 + 1 + 2 + 3 + 4 + 5 = 15
```

## Caso base e caso recursivo

A função possui uma condição para tratar valores inválidos:

```python
if n <= 0:
```

Nesse caso, o programa solicita novamente um número inteiro e positivo. :contentReference[oaicite:2]{index=2}

O processo recursivo acontece enquanto:

```python
elif cont <= n:
```

Nesse trecho, o valor de `cont` é adicionado à soma, o contador é incrementado e a função chama a si mesma novamente. :contentReference[oaicite:3]{index=3}

Quando `cont` deixa de satisfazer essa condição, o programa exibe o resultado e encerra a função. :contentReference[oaicite:4]{index=4}

## Conceitos praticados

Durante o desenvolvimento desta atividade foram aplicados os seguintes conceitos:

- Recursividade;
- Funções em Python;
- Parâmetros com valores padrão;
- Caso base;
- Caso recursivo;
- Variáveis acumuladoras;
- Incremento de valores;
- Entrada de dados pelo usuário;
- Validação de dados;
- Retorno de funções;
- Desenvolvimento de algoritmos sem estruturas de repetição.

## Restrição da atividade

A atividade determinava que **não fosse utilizado nenhum laço ou estrutura de repetição** no programa.

Por esse motivo, a repetição necessária para realizar a soma foi implementada exclusivamente por meio de **chamadas recursivas**.

Não foram utilizados:

```python
for
while
```

## Estrutura do diretório

```text
modulo-4/
│
├── README.md
└── atividade-4.py
```

## Como executar

1. Abra o terminal na pasta do módulo.
2. Execute o programa:

```bash
python3 atividade-4.py
```

3. Informe um número inteiro e positivo.
4. O programa realizará a soma de forma recursiva.
5. O resultado será exibido na tela.

## Exemplo de execução

Para a entrada:

```text
Digite um número inteiro e positivo: 5
```

O programa realiza:

```text
0 + 1 + 2 + 3 + 4 + 5
```

E apresenta:

```text
A soma dos números de 0 até 5 é: 15
```

## Competências desenvolvidas

Esta atividade permitiu praticar:

- Desenvolvimento de funções recursivas;
- Compreensão do funcionamento de chamadas recursivas;
- Utilização de parâmetros para controlar a recursão;
- Utilização de variáveis acumuladoras;
- Identificação de condições de parada;
- Desenvolvimento do pensamento algorítmico;
- Implementação de uma solução sem estruturas de repetição.

---

**Autor:** Mateus Costa Santos  
**Disciplina:** Algoritmos e Programação II  
**Instituição:** Universidade Federal de Mato Grosso do Sul (UFMS)

## Repositório

Esta atividade faz parte de um repositório onde estão organizadas as atividades desenvolvidas durante a disciplina.

**GitHub:** https://github.com/CostaMateus7/algoritmos-programacao-2