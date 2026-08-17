# Módulo 5 – Algoritmos de Ordenação

> **Status:** ✅ Concluído  
> **Disciplina:** Algoritmos e Programação II  
> **Algoritmo:** Insertion Sort

## Descrição

Nesta atividade foi realizada uma demonstração visual do funcionamento do algoritmo de ordenação **Insertion Sort**.

A proposta consistiu em criar um vetor com 5 números em ordem inversa e aplicar o algoritmo passo a passo, registrando visualmente cada estado do vetor até que todos os elementos estivessem ordenados.

## Objetivos da atividade

A atividade teve como objetivos:

- Compreender o funcionamento do algoritmo Insertion Sort;
- Criar um vetor com 5 elementos inicialmente desordenados em ordem inversa;
- Aplicar o algoritmo passo a passo;
- Observar a evolução da parte ordenada do vetor;
- Registrar visualmente cada etapa da ordenação;
- Obter ao final o vetor completamente ordenado.

## Vetor utilizado

O vetor escolhido para a atividade foi:

```text
[12, 8, 5, 3, 1]
```

## Passo a passo da ordenação

O Insertion Sort considera inicialmente o primeiro elemento como uma parte já ordenada e, a cada passo, insere o próximo elemento na posição adequada.

### Vetor inicial

```text
[12, 8, 5, 3, 1]
```

### Passo 1 – Inserção do 8

```text
[8, 12, 5, 3, 1]
```

### Passo 2 – Inserção do 5

```text
[5, 8, 12, 3, 1]
```

### Passo 3 – Inserção do 3

```text
[3, 5, 8, 12, 1]
```

### Passo 4 – Inserção do 1

```text
[1, 3, 5, 8, 12]
```

Ao final do processo, todos os elementos encontram-se ordenados em ordem crescente.

## Funcionamento do Insertion Sort

O **Insertion Sort** divide conceitualmente o vetor em duas partes:

```text
[ PARTE ORDENADA ] | [ ELEMENTOS A PROCESSAR ]
```

A cada passo:

1. O próximo elemento é selecionado;
2. Os elementos maiores da parte ordenada são deslocados;
3. O elemento selecionado é inserido em sua posição correta;
4. A parte ordenada aumenta.

Exemplo:

```text
[12] | 8, 5, 3, 1

[8, 12] | 5, 3, 1

[5, 8, 12] | 3, 1

[3, 5, 8, 12] | 1

[1, 3, 5, 8, 12]
```

## Registro visual da atividade

A atividade foi realizada manualmente, conforme solicitado, registrando a evolução do vetor durante a aplicação do Insertion Sort.

![Demonstração do Insertion Sort](imagens/insertion-sort.jpg)

## Conceitos praticados

Durante esta atividade foram trabalhados:

- Algoritmos de ordenação;
- Insertion Sort;
- Comparação de elementos;
- Inserção de elementos;
- Ordenação crescente;
- Vetores;
- Análise passo a passo de algoritmos.

## Competências desenvolvidas

Esta atividade permitiu compreender de forma prática como o Insertion Sort constrói progressivamente uma região ordenada do vetor, inserindo cada novo elemento na posição adequada.

---

**Autor:** Mateus Costa Santos  
**Disciplina:** Algoritmos e Programação II  
**Instituição:** Universidade Federal de Mato Grosso do Sul (UFMS)

## Repositório

Esta atividade faz parte de um repositório onde estão organizadas as atividades desenvolvidas durante a disciplina.

**GitHub:** https://github.com/CostaMateus7/algoritmos-programacao-2