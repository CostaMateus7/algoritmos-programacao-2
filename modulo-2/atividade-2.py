"""
Algoritmos e Programação II - Módulo 2

Atividade: Separação de números pares e ímpares
Autor: Mateus Costa Santos

Repositório:
https://github.com/CostaMateus7/algoritmos-programacao-2
"""

import random
def criar_lista():
    lista = []
    for _ in range(100):
        numero = random.randint(1, 100000)
        lista.append(numero)
    return lista

def separar_lista(lista):
    lista_pares = []
    lista_impares = []
    for numero in lista:
        if numero % 2 == 0:
            lista_pares.append(numero)
        else:
            lista_impares.append(numero)
    return lista_pares, lista_impares

print("Lista de números aleatórios:")
numeros = criar_lista()
print(numeros)
pares, impares = separar_lista(numeros)
print("Números pares:", pares)
print("Números ímpares:", impares)
