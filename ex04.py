################################################################
# Descrição: Calcular a área total de uma residência.
# Parâmetros de entrada: Nome, largura e comprimento dos
# cômodos e confirmação para continuar.
# Valores de saída: Área individual de cada cômodo e área
# total da residência em metros quadrados.
# Autor: Nicolas Vicente Sanches.
################################################################

total = 0
continuar = "SIM"

while continuar == "SIM":
    nome = input("Nome do comodo: ")
    largura = float(input("Largura do comodo: "))
    comprimento = float(input("Comprimento do comodo: "))

    area = largura * comprimento
    total = total + area

    print("Area do {}: {} m2".format(nome, area))

    continuar = input("Deseja cadastrar outro comodo? (SIM/NAO): ")
    continuar = continuar.upper()

print("Area total da residencia: {} m2".format(total))
