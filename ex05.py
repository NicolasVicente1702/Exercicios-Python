################################################################
# Descrição: Realizar uma divisão utilizando laço de repetição.
# Parâmetros de entrada: Dividendo e divisor.
# Valores de saída: Quociente inteiro da divisão.
# Autor: Nicolas Vicente Sanches.
################################################################

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

if divisor == 0:
    print("Nao e possivel dividir por zero.")
else:
    quociente = 0
    resto = abs(dividendo)
    divisor = abs(divisor)

    while resto >= divisor:
        resto = resto - divisor
        quociente = quociente + 1

    if (dividendo < 0 and divisor != 0):
        quociente = -quociente

    print("Quociente: {}".format(quociente))
