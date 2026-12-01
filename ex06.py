################################################################
# Descrição: Calcular a menor, a maior e a média das temperaturas.
# Valores de saída: Menor temperatura, maior temperatura
# e média das temperaturas informadas.
# Autor: Nicolas Vicente Sanches.
################################################################

A = []
soma = 0

for i in range(20):
    temperatura = float(input("Digite a temperatura: "))

    A.append(temperatura)
    soma = soma + temperatura

menor = min(A)
maior = max(A)
media = soma / 20

print("Menor temperatura: {}".format(menor))
print("Maior temperatura: {}".format(maior))
print("Media das temperaturas: {}".format(media))
