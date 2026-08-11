def calcular_numeros(n, cont = 0, soma = 0):
    if n <= 0:
        print("Número inválido. Digite um número inteiro e positivo.")
        n = int(input("Digite um número inteiro e positivo: "))
        return calcular_numeros(n)
    elif cont <= n:
        soma += cont
        cont += 1
        return calcular_numeros(n, cont, soma)
    else:
        print("A soma dos números de 0 até", n, "é:", soma)
        return  
    
n = int(input("Digite um número inteiro e positivo: "))
calcular_numeros(n)
