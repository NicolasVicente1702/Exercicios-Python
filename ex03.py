################################################################
# Descrição: Calcular a soma, a média e a quantidade de números positivos.
# Parâmetros de entrada: Valores numéricos informados pelo usuário.
# Valores de saída: Somatório, média e quantidade de valores lidos.
# Autor: Nicolas Vicente Sanches.
################################################################

soma = 0
quantidade = 0

numero = float(input("Digite um numero: "))

while numero >= 0:
    soma = soma + numero
    quantidade = quantidade + 1

    numero = float(input("Digite outro numero: "))

if quantidade > 0:
    media = soma / quantidade

    print("Somatorio: {}".format(soma))
    print("Media: {}".format(media))
    print("Total de valores: {}".format(quantidade))
else:
    print("Nenhum valor positivo foi informado.")
