# Sistema de razas de perros por pais de origen

razas = {
    "1": {"pais": "Alemania",   "razas": ["Pastor Aleman", "Doberman", "Rottweiler", "Dachshund", "Gran Danes"]},
    "2": {"pais": "Francia",    "razas": ["Bulldog Frances", "Caniche", "Basset Hound", "Briard"]},
    "3": {"pais": "Inglaterra", "razas": ["Bulldog Ingles", "Labrador", "Beagle", "Border Collie"]},
    "4": {"pais": "Japon",      "razas": ["Akita Inu", "Shiba Inu", "Spitz Japones", "Kishu"]},
    "5": {"pais": "Mexico",     "razas": ["Xoloitzcuintle", "Chihuahua"]},
    "6": {"pais": "Rusia",      "razas": ["Husky Siberiano", "Samoyedo", "Borzoi"]},
    "7": {"pais": "Espana",     "razas": ["Galgo Espanol", "Mastin Espanol", "Perro de Agua Espanol"]},
}

print("Paises disponibles:")
print()
for clave, info in razas.items():
    print(f"{clave}. {info['pais']}")

print()
opcion = input("Selecciona el numero del pais: ")

if opcion not in razas:
    print("Opcion no valida")
    exit()

pais_elegido = razas[opcion]["pais"]
lista_razas  = razas[opcion]["razas"]

print()
print(f"Razas de {pais_elegido}:")
print()
for i, raza in enumerate(lista_razas, 1):
    print(f"{i}. {raza}")

print()
num = input("Selecciona el numero de la raza: ")

if num.isdigit() and 1 <= int(num) <= len(lista_razas):
    print()
    print("Raza seleccionada:", lista_razas[int(num) - 1])
    print("Pais de origen:", pais_elegido)
else:
    print("Numero no valido")
