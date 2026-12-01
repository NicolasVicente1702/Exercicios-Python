################################################################
# Descrição: Calcular a quantidade total de grãos em um tabuleiro de xadrez.
# Parâmetros de entrada: Não possui entrada de dados.
# Valores de saída: Quantidade total de grãos acumulados
# nos 64 quadros.
# Autor: Nicolas Vicente Sanches.
################################################################

graos = 1
total = 0

for quadro in range(1, 65):
    total = total + graos
    graos = graos * 2

print("Total de graos de trigo: {}".format(total))
