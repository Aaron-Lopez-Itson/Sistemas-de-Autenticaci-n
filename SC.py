import time
import itertools
import string

print("=== Simulador de Fuerza Bruta ===")

# Contraseña correcta
contrasena_correcta = input("Ingresa la contraseña numerica: ")

# solo tenga numeros
if not contrasena_correcta.isdigit():
    print("Error: la contraseña debe contener solo numeros")
    exit()

# Datos iniciales
longitud = len(contrasena_correcta)
caracteres = "0123456789"

# Calculo de combinaciones
combinaciones = len(caracteres) ** longitud

print(f"\nCombinaciones posibles: {combinaciones:,}")
print(f"Contraseña correcta: {contrasena_correcta}")

# Inicio del temporizador
inicio = time.time()

intentos = 0
encontrada = False

for intento in itertools.product(caracteres, repeat=longitud):

    intentos += 1

    intento_actual = "".join(intento)

    if intento_actual == contrasena_correcta:
        encontrada = True
        break

# Fin del temporizador
fin = time.time()

tiempo_segundos = fin - inicio

# Conversiones
minutos = tiempo_segundos / 60
horas = minutos / 60
dias = horas / 24
anos = dias / 365

# Resultados
print("\n=== RESULTADOS ===")
print(f"Contraseña encontrada: {intento_actual}")
print(f"Intentos realizados: {intentos:,}")
print(f"Tiempo estimado en segundos: {tiempo_segundos:.6f}")
print(f"Minutos: {minutos:.6f}")
print(f"Horas: {horas:.6f}")
print(f"Dias: {dias:.6f}")
print(f"Años: {anos:.12f}")
