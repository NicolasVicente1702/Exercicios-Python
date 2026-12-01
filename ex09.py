################################################################
# Descrição: Validar e juntar duas matrizes em uma terceira.
# Parâmetros de entrada: Valores inteiros para preencher
# as matrizes A e B, respeitando suas condições.
# Valores de saída: Elementos da matriz C com 24 elementos.
# Autor: Nicolas Vicente Sanches.
################################################################

A = []
B = []
C = []

for i in range(12):
    numero = int(input("Digite um numero para A: "))

    while numero % 2 != 0 and numero % 3 != 0:
        print("Valor invalido! Digite um numero divisivel por 2 ou 3.")
        numero = int(input("Digite outro numero: "))

    A.append(numero)

for i in range(12):
    numero = int(input("Digite um numero para B: "))

    while numero % 5 == 0:
        print("Valor invalido! Nao pode ser multiplo de 5.")
        numero = int(input("Digite outro numero: "))

    B.append(numero)

C = A + B

print("Elementos da matriz C:")

for i in range(24):
    print(C[i])
