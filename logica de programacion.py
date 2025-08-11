import random  # Sirve para que la computadora pueda elegir al azar

# Opciones válidas
opciones = ["piedra", "papel", "tijeras"]

# Mostrar mensaje inicial
print("🎮 Bienvenido al juego Piedra, Papel o Tijeras")
print("Escribe tu elección exactamente como aparece: piedra, papel o tijeras")

# Pedir elección al usuario
usuario = input("Tu elección: ").lower()  # .lower() convierte a minúsculas

# Validar que el usuario eligió algo correcto
if usuario not in opciones:
    print("⚠ Opción no válida. Intenta de nuevo.")