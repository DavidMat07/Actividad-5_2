"""
Empresa de transporte - Cálculo de abono para las marismas de Trebujena
Comparación de rendimiento: Listas tradicionales vs List Comprehension vs Generadores
"""

import time
import random

# Configuración
NUM_FINCAS = 100000
PESO_MIN = 50
PESO_MAX = 500
INCREMENTO = 1.10  # 10% por pérdidas

# Función para generar datos aleatorios de abono por finca
def generar_dato_abono():
    return random.randint(PESO_MIN, PESO_MAX)


print("=" * 60)
print("CÁLCULO DE ABONO PARA LAS MARISMAS DE TREBUJENA")
print(f"Número de fincas: {NUM_FINCAS:,}")
print(f"Incremento por pérdidas: 10%")
print("=" * 60)
print()


# ============================================
# 1. LISTA TRADICIONAL
# ============================================
print("=== LISTA TRADICIONAL ===")
inicio = time.time()

# Generar lista de abonos necesarios
abonos_lista = []
for _ in range(NUM_FINCAS):
    abonos_lista.append(generar_dato_abono())

# Calcular total con incremento
total_lista = 0
for abono in abonos_lista:
    total_lista += abono * INCREMENTO

fin = time.time()
tiempo_lista = fin - inicio

print(f"Total: {total_lista:.2f} kg")
print(f"Tiempo: {tiempo_lista:.6f} segundos")
print()


# ============================================
# 2. LIST COMPREHENSION
# ============================================
print("=== LIST COMPREHENSION ===")
inicio = time.time()

# Generar lista usando comprensión
abonos_comprension = [generar_dato_abono() for _ in range(NUM_FINCAS)]

# Calcular total con incremento usando sum y comprensión
total_comprension = sum(abono * INCREMENTO for abono in abonos_comprension)

fin = time.time()
tiempo_comprension = fin - inicio

print(f"Total: {total_comprension:.2f} kg")
print(f"Tiempo: {tiempo_comprension:.6f} segundos")
print()


# ============================================
# 3. GENERADOR
# ============================================
print("=== GENERADOR ===")
inicio = time.time()

# Definir generador para abonos
def generador_abonos(n):
    """Generador que produce cantidades de abono una a una"""
    for _ in range(n):
        yield generar_dato_abono()

# Calcular total directamente desde el generador
total_generador = sum(abono * INCREMENTO for abono in generador_abonos(NUM_FINCAS))

fin = time.time()
tiempo_generador = fin - inicio

print(f"Total: {total_generador:.2f} kg")
print(f"Tiempo: {tiempo_generador:.6f} segundos")
print()


# ============================================
# RESUMEN COMPARATIVO
# ============================================
print("=" * 60)
print("RESUMEN COMPARATIVO")
print("=" * 60)
print(f"{'Método':<25} {'Tiempo (s)':<15} {'Diferencia'}")
print("-" * 60)

tiempos = [
    ("Lista tradicional", tiempo_lista),
    ("List comprehension", tiempo_comprension),
    ("Generador", tiempo_generador)
]

tiempo_min = min(t[1] for t in tiempos)

for nombre, tiempo in tiempos:
    diferencia = ((tiempo - tiempo_min) / tiempo_min * 100) if tiempo_min > 0 else 0
    print(f"{nombre:<25} {tiempo:<15.6f} {diferencia:+.2f}%")

print()
print(f"Método más rápido: {min(tiempos, key=lambda x: x[1])[0]}")
print("=" * 60)