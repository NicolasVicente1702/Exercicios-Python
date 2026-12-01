################################################################
# Descrição: Calcular o somatório dos elementos de um vetor.
# Parâmetros de entrada: 20 valores inteiros.
# Valores de saída: Elementos do vetor B com seus respectivos
# somatórios.
# Autor: Nicolas Vicente Sanches.
################################################################

A = []
B = []

for i in range(20):
    numero = int(input("Digite um numero inteiro: "))
    A.append(numero)

for i in range(20):
    soma = 0

    for j in range(1, A[i] + 1):
        soma = soma + j

    B.append(soma)

print("Elementos do vetor B:")

for i in range(20):
    print(B[i])
