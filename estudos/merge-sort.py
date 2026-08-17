def merge_sort(lista):
    """
    Ordena uma lista utilizando o algoritmo Merge Sort.
    """

    # PASSO 1 - CASO BASE DA RECURSÃO
    # Se a lista tiver 0 ou 1 elemento, ela já está ordenada.
    if len(lista) <= 1:
        return lista

    # PASSO 2 - DIVIDIR A LISTA
    # Encontramos o meio da lista.
    meio = len(lista) // 2

    # Criamos duas metades:
    esquerda = lista[:meio]
    direita = lista[meio:]

    # PASSO 3 - APLICAR RECURSÃO NAS DUAS METADES
    # Cada metade será dividida novamente até chegar
    # a listas com apenas 1 elemento.
    esquerda = merge_sort(esquerda)
    direita = merge_sort(direita)

    # PASSO 4 - JUNTAR AS DUAS PARTES JÁ ORDENADAS
    return merge(esquerda, direita)


def merge(esquerda, direita):
    """
    Junta duas listas já ordenadas em uma única lista ordenada.
    """

    # Lista que armazenará o resultado final da junção.
    resultado = []

    # i controla a posição atual da lista da esquerda.
    i = 0

    # j controla a posição atual da lista da direita.
    j = 0

    # PASSO 5 - COMPARAR OS ELEMENTOS DAS DUAS LISTAS
    # Enquanto ainda existirem elementos nas duas listas,
    # comparamos o elemento atual de cada uma.
    while i < len(esquerda) and j < len(direita):

        # Se o elemento da esquerda for menor,
        # ele entra primeiro no resultado.
        if esquerda[i] < direita[j]:
            resultado.append(esquerda[i])
            i += 1

        # Caso contrário, entra o elemento da direita.
        else:
            resultado.append(direita[j])
            j += 1

    # PASSO 6 - ADICIONAR OS ELEMENTOS QUE SOBRARAM
    # Quando uma das listas termina,
    # os elementos restantes da outra já estão ordenados.
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])

    # Retorna a lista resultante já ordenada.
    return resultado


# LISTA DE TESTE
numeros = [10, 1, 8, 2, 7, 12, 9]

print("Lista original: ")
print(numeros)

lista_ordenada = merge_sort(numeros)

print("Lista ordenada:")
print(lista_ordenada)
