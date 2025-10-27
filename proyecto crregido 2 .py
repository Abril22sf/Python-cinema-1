nombre_usuario = ""

def mostrar_peliculas():
    global nombre_usuario
    peliculas = {
        1: {"nombre": "El Conjuro 4", "edad_minima": 18},
        2: {"nombre": "Los Ilusionistas 3", "edad_minima": 13},
        3: {"nombre": "Mision Imposible", "edad_minima": 13},
        4: {"nombre": "Deadpool y Wolverine", "edad_minima": 16}
    }
    
   
    while True:
        nombre_usuario = input("Ingrese su nombre: ").strip()
        if len(nombre_usuario) > 0:
            print(f"Nombre ingresado: {nombre_usuario}")
            break
        print("El nombre no puede estar vacío. Intente de nuevo.")
    
    
    while True:
        edad = input("Ingrese su edad: ")
        if edad.isdigit() and 1 <= int(edad) <= 100:
            edad = int(edad)
            print(f"Edad ingresada: {edad}")
            break
        print("Edad inválida. Ingrese un número entre 1 y 100.")
    
    print("\nCartelera disponible (según su edad):")
    hay_peliculas = False
    for numero in peliculas:
        if edad >= peliculas[numero]["edad_minima"]:
            print(f"{numero}. {peliculas[numero]['nombre']} (Edad mínima: {peliculas[numero]['edad_minima']}+)")
            hay_peliculas = True
    
    if not hay_peliculas:
        print(f"Lo sentimos, {nombre_usuario}, no hay películas disponibles para tu edad.")
        exit()  # Termina el programa
    
    while True:
        opcion = input("\nSeleccione el número de la película: ")
        if opcion.isdigit() and int(opcion) in peliculas:
            if edad >= peliculas[int(opcion)]["edad_minima"]:
                print(f"Película seleccionada: {peliculas[int(opcion)]['nombre']}")
                return peliculas[int(opcion)]["nombre"]
            else:
                print("No tienes la edad mínima para esta película. Elige otra.")
        else:
            print("Opción inválida. Seleccione un número de la lista.")

def mostrar_horarios(pelicula):
    horarios = {
        "El Conjuro 4": ["3:00 pm", "6:00 pm", "9:00 pm"],
        "Los Ilusionistas 3": ["2:00 pm", "5:00 pm", "8:00 pm"],
        "Mision Imposible": ["12:00 pm", "4:30 pm", "7:30 pm"],
        "Deadpool y Wolverine": ["1:00 pm", "2:30 pm", "6:00 pm"]
    }
    
    print(f"\nHorarios disponibles para {pelicula}:")
    contador = 1
    for horario in horarios[pelicula]:
        print(f"{contador}. {horario}")
        contador += 1
    
    while True:
        opcion = input("\nSeleccione el número del horario: ")
        if opcion.isdigit() and 1 <= int(opcion) <= len(horarios[pelicula]):
            print(f"Horario seleccionado: {horarios[pelicula][int(opcion) - 1]}")
            return horarios[pelicula][int(opcion) - 1]
        else:
            print("Horario inválido. Seleccione un número de la lista.")
            
def main():
    print("Bienvenido al sistema de compra de entradas de cine")

    pelicula = mostrar_peliculas()
    horario = mostrar_horarios(pelicula)
   
    
  
    print("\n--- Confirmación de su compra ---")
    print(f"Usuario: {nombre_usuario}")
    print(f"Película: {pelicula}")
    print(f"¡Gracias, {nombre_usuario}, por tu compra!")


main()