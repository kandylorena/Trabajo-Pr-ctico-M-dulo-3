#Ejercicio 1:
while True:
    numero = int(input("ingresa un numero del 1 al 100: "))
    if numero < 1 or numero >= 100:
        print("No es posible realizarlo intenta de nuevo")
    else:
        if numero % 2 == 0:
            print(f"los numero pares siguientes son :{list(range(numero + 2, 101, 2))}")
        else:
            print(f"los numero impares siguientes son :{list(range(numero + 2, 100, 2))}")
        break


#Ejercicio 2:
# 1. Creamos la lista vacía
notas = []

# 2. Usamos un for para pedir las notas 5 veces
for i in range(5):
    nota = float(input(f"Ingresa la nota {i+1}: "))
    notas.append(nota)

# 3. Cálculos automáticos con funciones de Python
media = sum(notas) / 5
maxima = max(notas)
minima = min(notas)

# 4. Resultados

print("Notas ingresadas:", notas)
print("Promedio:", media)
print("La mayor es:", maxima)
print("La menor es:", minima)

#Ejercicio 3:
# 1. Definimos las listas con la información
nombres_meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", 
                 "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

dias_meses = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# 2. Pedimos el número al usuario
numero_mes = int(input("Introduce el número de mes (1-12): "))

# 3. Validamos que el número sea correcto
if 1 <= numero_mes <= 12:
    #  Restamos 1 porque las listas empiezan en el índice 0
    indice = numero_mes - 1
    
    nombre = nombres_meses[indice]
    cantidad_dias = dias_meses[indice]
    
    print(f"El mes {numero_mes} es {nombre} y tiene {cantidad_dias} días.")
else:
    print("Número de mes inválido. Debe ser entre 1 y 12.")