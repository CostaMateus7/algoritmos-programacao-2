def quick_sort(lista):

    # CASO BASE
    # Uma lista com 0 ou 1 elemento já está ordenada.
    if len(lista) <= 1:
        return lista

    # PASSO 1 - ESCOLHER O PIVÔ
    # Neste exemplo, escolhemos o primeiro elemento.
    pivo = lista[0]

    menores = []
    iguais = []
    maiores = []

    # PASSO 2 - PARTICIONAR A LISTA
    # Separamos os elementos comparando-os com o pivô.
    for numero in lista:

        if numero < pivo:
            menores.append(numero)

        elif numero == pivo:
            iguais.append(numero)

        else:
            maiores.append(numero)

    # PASSO 3 - RECURSÃO
    # Ordenamos separadamente os menores e os maiores.
    menores = quick_sort(menores)
    maiores = quick_sort(maiores)

    # PASSO 4 - JUNTAR
    # menores + pivô(s) + maiores
    return menores + iguais + maiores


# TESTE
numeros = [10, 1, 8, 2, 7, 12, 9]

print("Lista original:")
print(numeros)

lista_ordenada = quick_sort(numeros)

print("Lista ordenada:")
print(lista_ordenada)