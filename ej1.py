# Calcular el mayor de dos números ingresados por teclado usando un operador ternario.
num_a = int(input("Ingrese un número: "))
num_b = int(input("Ingrese otro número diferente: "))
#Lo puedo guardar en una variable
num_mayor = num_a if num_a > num_b else num_b
print("El mayor de los dos números es: ", num_mayor)
