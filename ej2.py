#Buscar una palabra en una lista ingresada por teclado usando args y un operador ternario.
def buscar_palabra(palabra, *args):
    return "Palabra encontrada" if palabra in args else "Palabra no encontrada"

lista = input("Ingrese palabras separadas con un espacio, sin comas: ").split() # Con split convertimos la cadena en lista 
buscar = input("Ingrese la palabra que desea buscar: ")
# Llamamos a la función desempaquetando la lista con *
print(buscar_palabra(buscar, *lista))






