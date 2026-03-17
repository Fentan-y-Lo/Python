"""
Sistema de Selección de Colores por Género - Terminal
"""

COLORES = {
    "mujer": [
        "Rosa Pétalo", "Fucsia", "Lila", "Lavanda",
        "Coral", "Melocotón", "Magenta", "Orquídea",
    ],
    "hombre": [
        "Azul Navy", "Azul Acero", "Gris Pizarra", "Verde Oliva",
        "Teal", "Carbón", "Rojo Oscuro", "Azul Marino",
    ]
}

print("=== Selector de Colores por Género ===\n")
print("1. Mujer")
print("2. Hombre")

opcion = input("\nElige tu género (1/2): ").strip()

if opcion == "1":
    genero = "mujer"
elif opcion == "2":
    genero = "hombre"
else:
    print("Opción no válida.")
    exit()

colores = COLORES[genero]

print(f"\nColores disponibles para {genero}:\n")
for i, color in enumerate(colores, 1):
    print(f"  {i}. {color}")

seleccion = input("\nElige un número de color: ").strip()

if seleccion.isdigit() and 1 <= int(seleccion) <= len(colores):
    color_elegido = colores[int(seleccion) - 1]
    print(f"\nColor asignado: {color_elegido}")
else:
    print("Número no válido.")