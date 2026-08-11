# Módulo 4 – Noções de Eficiência e Recursividade

> **Status:** ✅ Concluído  
> **Disciplina:** Algoritmos e Programação II  
> **Linguagem:** Python 3

## Descrição

Nesta atividade foi desenvolvido um programa em Python utilizando **recursividade** para calcular a soma dos `N` primeiros números naturais.

O programa solicita ao usuário que informe um número natural positivo e utiliza uma função recursiva para calcular a soma de todos os números naturais até o valor informado.

Como requisito da atividade, não foi utilizada nenhuma estrutura de repetição (`for` ou `while`) no programa.

## Objetivos da atividade

O programa desenvolvido é capaz de:

- Solicitar ao usuário um número natural inteiro e positivo;
- Implementar uma função recursiva para realizar a soma;
- Calcular a soma de todos os números naturais até o valor informado;
- Evitar o uso de estruturas de repetição;
- Exibir na tela o resultado da soma.

## Conceito de recursividade

A **recursividade** é uma técnica em que uma função chama a si mesma para resolver um problema.

Para que uma função recursiva funcione corretamente, é necessário possuir:

- **Caso base:** condição que determina quando a recursão deve parar;
- **Caso recursivo:** situação em que a função chama a si mesma, aproximando-se do caso base.

### Exemplo

Para calcular a soma dos números de `1` até `N`:

```text
soma(N) = N + soma(N - 1)
```

O processo continua até chegar ao caso base:

```text
soma(1) = 1
```

Por exemplo, para `N = 5`:

```text
soma(5)
   ↓
5 + soma(4)
       ↓
    4 + soma(3)
            ↓
         3 + soma(2)
                 ↓
              2 + soma(1)
                      ↓
                     1
```

Resultado:

```text
5 + 4 + 3 + 2 + 1 = 15
```

## Conceitos praticados

Durante o desenvolvimento desta atividade foram aplicados os seguintes conceitos:

- Recursividade;
- Funções em Python;
- Caso base;
- Caso recursivo;
- Parâmetros e retorno de funções;
- Entrada de dados pelo usuário;
- Conversão de tipos;
- Operações matemáticas;
- Estrutura de decisão;
- Algoritmos sem utilização de estruturas de repetição.

## Restrição da atividade

Um dos requisitos do exercício foi **não utilizar nenhum laço ou estrutura de repetição** no programa.

Portanto, não foram utilizadas estruturas como:

```python
for
while
```

A repetição necessária para realizar a soma foi obtida exclusivamente por meio da **recursividade**.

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

3. Informe um número natural inteiro e positivo quando solicitado.
4. O programa realizará a soma de forma recursiva.
5. O resultado será exibido na tela.

## Exemplo de execução

```text
Digite um número natural positivo: 5

A soma dos primeiros 5 números naturais é: 15
```

## Competências desenvolvidas

Esta atividade permitiu praticar:

- Desenvolvimento de funções recursivas;
- Identificação de casos base e casos recursivos;
- Decomposição de problemas em etapas menores;
- Desenvolvimento do pensamento algorítmico;
- Implementação de soluções sem estruturas de repetição;
- Manipulação de parâmetros e valores de retorno em funções Python.

---

**Autor:** Mateus Costa Santos  
**Disciplina:** Algoritmos e Programação II  
**Instituição:** Universidade Federal de Mato Grosso do Sul (UFMS)

## Repositório

Esta atividade faz parte de um repositório onde estão organizadas as atividades desenvolvidas durante a disciplina.

**GitHub:** https://github.com/CostaMateus7/algoritmos-programacao-2