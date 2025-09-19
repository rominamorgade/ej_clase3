#Calcular el promedio de una lista de números usando args y un operador ternario.
def promedio(*args):
    #uso el sum en reemplazo del acumulador para simplificar.
    return sum(args) / len(args) if len(args) > 0 else "No has ingresado ningún número"
print("El promedio es:",promedio(20, 30, 40, 50))


