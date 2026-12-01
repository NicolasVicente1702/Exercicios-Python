################################################################
# Descrição: Apresentar as potências de 3 de 0 até 15.
# Parâmetros de entrada: Não possui entrada de dados.
# Valores de saída: Resultados das potências de 3, do expoente 0 até 15.
# Autor: Nicolas Vicente Sanches.
################################################################

base = 3
resultado = 1

for expoente in range(16):
    print("{} elevado a {} = {}".format(base, expoente, resultado))
    resultado = resultado * base
