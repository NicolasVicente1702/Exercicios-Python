################################################################
# Descrição: Criar um vetor B a partir dos valores de um vetor A.
# Parâmetros de entrada: 15 valores reais.
# Valores de saída: Elementos do vetor B após a aplicação
# da regra de formação.
# Autor: Nicolas Vicente Sanches.
################################################################

A = []
B = []

for i in range(15):
    numero = float(input("Digite um numero: "))
    A.append(numero)

for i in range(15):
    if i % 2 == 0:
        resultado = A[i] / 2
    else:
        resultado = A[i] * 1.5

    B.append(resultado)

print("Elementos do vetor B:")

for i in range(15):
    print(B[i])
