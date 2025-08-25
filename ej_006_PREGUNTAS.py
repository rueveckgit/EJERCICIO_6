#Creado por Danna Henao
#Creado el 24/08/25

#Mini cuestionario de cultura general de 3 preguntas

nombre = input("Ingresa tu nombre: ")
print(f"Bienvenido a nuestro mini juego {nombre}")
print("Debes responder 3 preguntas, ganas si aciertas la mayoría.")

puntos = 0

print("1) ¿Cuál es el planeta más cercano al Sol?")
print("""opciones
      a) Venus
      b) Mercurio
      c) Marte""")
respuesta1 = input("Tu respuesta: ").lower()

if respuesta1 == "b":
    puntos += 1

print("2) ¿En qué continente está Egipto?")
print("""opciones
      a) Asia
      b) Europa
      c) África""")
respuesta2 = input("Tu respuesta: ").lower()

if respuesta2 == "c":
    puntos += 1

print("3) ¿Cuánto es 9 x 9?")
print("""Opciones
      a) 81
      b) 72
      c) 99""")
respuesta3 = input("Tu respuesta: ").lower()

if respuesta3 == "a":
    puntos += 1

print(f"Has acertado {puntos} de 3 preguntas.")

if puntos >= 2:
    print("Ganaste!!")
else:
    print("Perdiste, inténtalo de nuevo.")