# Ejercicios de algoritmos secuenciales en Python
# Un algoritmo secuencial ejecuta las instrucciones una tras otra,
# sin decisiones (if) ni repeticiones (for / while).
# Estructura de cada ejercicio: DATOS DE ENTRADA -> PROCESO -> SALIDA


# ---------------------------------------------------------------
# EJERCICIO 1: Saludo y edad del próximo año
# ---------------------------------------------------------------
print("=== Ejercicio 1: Saludo ===")

# DATOS DE ENTRADA
nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))   # int() convierte el texto a número entero

# PROCESO
edad_proxima = edad + 1

# SALIDA
print("Hola", nombre)
print("El próximo año tendrás", edad_proxima, "años")
print()


# ---------------------------------------------------------------
# EJERCICIO 2: Área y perímetro de un rectángulo
# ---------------------------------------------------------------
print("=== Ejercicio 2: Rectángulo ===")

# DATOS DE ENTRADA
base = float(input("Ingrese la base: "))     # float() permite decimales
altura = float(input("Ingrese la altura: "))

# PROCESO
area = base * altura
perimetro = 2 * (base + altura)

# SALIDA
print("El área es:", area)
print("El perímetro es:", perimetro)
print()


# ---------------------------------------------------------------
# EJERCICIO 3: Total a pagar con IVA del 15 %
# ---------------------------------------------------------------
print("=== Ejercicio 3: Total con IVA ===")

# DATOS DE ENTRADA
precio = float(input("Ingrese el precio del producto: "))
cantidad = int(input("Ingrese la cantidad: "))

# PROCESO
IVA = 0.15                       # constante: no cambia durante el programa
subtotal = precio * cantidad
valor_iva = subtotal * IVA
total = subtotal + valor_iva

# SALIDA
print("Subtotal:", subtotal)
print("IVA (15%):", valor_iva)
print("Total a pagar:", total)
