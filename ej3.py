# Determinar si un numero es par o impar
def par_o_impar(numero):
    # uso operador ternario
    return "El número es par" if numero % 2 == 0 else "El número es impar"
entrada = int(input("Ingrese un número: "))
print(par_o_impar(entrada))
