################################################################
# Descrição: Contar os números ímpares e calcular seu percentual.
# Parâmetros de entrada: 10 valores inteiros.
# Valores de saída: Quantidade de números ímpares e
# percentual em relação aos 10 elementos armazenados.
# Autor: Nicolas Vicente Sanches.
################################################################

A = []
impares = 0

for i in range(10):
    numero = int(input("Digite um numero inteiro: "))
    A.append(numero)

    if numero % 2 != 0:
        impares = impares + 1

percentual = (impares / 10) * 100

print("Quantidade de numeros impares: {}".format(impares))
print("Percentual de numeros impares: {}%".format(percentual))
