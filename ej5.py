#Imprimir un mensaje de error si no se pasan suficientes argumentos
def imprimir_arg(*args):
    print("Argumentos ingresados:", args) if len(args) >= 2 else print("Error. No son suficientes argumentos")
# Prueba
imprimir_arg(10) # Imprime Error

