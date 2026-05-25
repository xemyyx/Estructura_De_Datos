import os
import subprocess
import sys

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def ejecutar_script(subcarpeta, nombre_archivo):
    limpiar_pantalla()
    print("==================================================")
    print(" EJECUTANDO: " + nombre_archivo)
    print("==================================================\n")

    carpeta_del_menu = os.path.dirname(os.path.abspath(__file__))
    ruta_absoluta_archivo = os.path.join(carpeta_del_menu, subcarpeta, nombre_archivo)

    if not os.path.exists(ruta_absoluta_archivo):
        print("Error: El archivo '" + nombre_archivo + "' no se encuentra en la carpeta.")
        print("Carpeta donde se busco:\n   " + os.path.join(carpeta_del_menu, subcarpeta))
        print("\nAsegurate de que el archivo este en esa ruta.")
    else:
        try:
            subprocess.run([sys.executable, ruta_absoluta_archivo], check=True)
        except Exception as e:
            print("\nOcurrio un error al ejecutar el script: " + str(e))

    print("\n==================================================")
    input("Presiona ENTER para regresar al menu principal...")

def submenu_practica_1():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("      PRACTICA 1:         ")
        print("==================================================")
        print("1. Ejercicio 1: Promedio de calificaciones")
        print("2. Ejercicio 2: Analisis de toneladas")
        print("3. Ejercicio 3 (Con Arreglos): Frecuencia de letras")
        print("4. Ejercicio 3 (Sin Arreglos): Frecuencia de letras")
        print("5. Ejercicio 4: Filtrado de duplicados")
        print("6. Volver al Menu Principal")
        print("==================================================")
        opcion = input("Selecciona una opcion: ")
        if opcion == "1": ejecutar_script("PRACTICA_1", "Ejercicio_1.py")
        elif opcion == "2": ejecutar_script("PRACTICA_1", "Ejercicio_2.py")
        elif opcion == "3": ejecutar_script("PRACTICA_1", "Ejercicio_3(Arreglos).py")
        elif opcion == "4": ejecutar_script("PRACTICA_1", "Ejercicio_3(Sin_arreglos).py")
        elif opcion == "5": ejecutar_script("PRACTICA_1", "Ejercicio_4.py")
        elif opcion == "6": break
        else: input("Opcion no valida. ENTER para reintentar...")

def submenu_practica_2():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("   PRACTICA 2:   ")
        print("==================================================")
        print("1. Matrices: Multiplicacion A x B")
        print("2. Coordenadas: Busqueda en Matriz 6x6")
        print("3. Asientos: Reservacion de asientos")
        print("4. DataFrame: Analisis de Housing.csv")
        print("5. Volver al Menu Principal")
        print("==================================================")
        opcion = input("Selecciona una opcion: ")
        if opcion == "1": ejecutar_script("PRACTICA_2", "matrices.py")
        elif opcion == "2": ejecutar_script("PRACTICA_2", "coordnadas.py")
        elif opcion == "3": ejecutar_script("PRACTICA_2", "asientos.py")
        elif opcion == "4": ejecutar_script("PRACTICA_2", "dataframe.py")
        elif opcion == "5": break
        else: input("Opcion no valida. ENTER para reintentar...")

def submenu_practica_3():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("          PRACTICA 3:            ")
        print("==================================================")
        print("1. BICOLAS: Operaciones de deposito y retiro")
        print("2. Colas: Simulacion de saldos")
        print("3. Fila de Banco: Gestion de turnos bancarios")
        print("4. Volver al Menu Principal")
        print("==================================================")
        opcion = input("Selecciona una opcion: ")
        if opcion == "1": ejecutar_script("PRACTICA_3", "BICOLAS.py")
        elif opcion == "2": ejecutar_script("PRACTICA_3", "colas.py")
        elif opcion == "3": ejecutar_script("PRACTICA_3", "Fila_de_Banco.py")
        elif opcion == "4": break
        else: input("Opcion no valida. ENTER para reintentar...")

def submenu_practica_4():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("    PRACTICA 4:     ")
        print("==================================================")
        print("1. Bicola Circular: Estructura base")
        print("2. Bicola Circular Ejercicio: Simulacion de turnos")
        print("3. Peticiones: Control con tiempo limite")
        print("4. Volver al Menu Principal")
        print("==================================================")
        opcion = input("Selecciona una opcion: ")
        if opcion == "1": ejecutar_script("PRACTICA_4", "bicola_circular.py")
        elif opcion == "2": ejecutar_script("PRACTICA_4", "bicola_circular_ejercicio.py")
        elif opcion == "3": ejecutar_script("PRACTICA_4", "Peticiones.py")
        elif opcion == "4": break
        else: input("Opcion no valida. ENTER para reintentar...")

def submenu_practica_5():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("               PRACTICA 5:                  ")
        print("==================================================")
        print("1. Pila: Clase base y operaciones")
        print("2. Pila de menor a mayor: Algoritmo de ordenamiento")
        print("3. Volver al Menu Principal")
        print("==================================================")
        opcion = input("Selecciona una opcion: ")
        if opcion == "1": ejecutar_script("PRACTICA_5", "Pila.py")
        elif opcion == "2": ejecutar_script("PRACTICA_5", "Pila_menor_a_mayor.py")
        elif opcion == "3": break
        else: input("Opcion no valida. ENTER para reintentar...")

def submenu_practica_6():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("          PRACTICA 6:            ")
        print("==================================================")
        print("1. Arbol Binario: Inorden, Preorden y Postorden")
        print("2. Volver al Menu Principal")
        print("==================================================")
        opcion = input("Selecciona una opcion: ")
        if opcion == "1": ejecutar_script("PRACTICA_6", "arbol_binario.py")
        elif opcion == "2": break
        else: input("Opcion no valida. ENTER para reintentar...")

def submenu_practica_7():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("    PRACTICA 7:     ")
        print("==================================================")
        print("1. Torres de Hanoi: Solucion recursiva")
        print("2. Practica 7: Recorrido BFS (Amplitud)")
        print("3. Dijkstra: Algoritmo de ruta mas corta")
        print("4. Volver al Menu Principal")
        print("==================================================")
        opcion = input("Selecciona una opcion: ")
        if opcion == "1": ejecutar_script("PRACTICA_7", "Hanoi_torres.py")
        elif opcion == "2": ejecutar_script("PRACTICA_7", "Practica_7.py")
        elif opcion == "3": ejecutar_script("PRACTICA_7", "Dijkstra.py")
        elif opcion == "4": break
        else: input("Opcion no valida. ENTER para reintentar...")

def menu_principal():
    while True:
        limpiar_pantalla()
        print("==================================================")
        print("    PLATAFORMA INTEGRADORA - PROYECTO FINAL       ")
        print("==================================================")
        print("1. Practica 1")
        print("2. Practica 2")
        print("3. Practica 3")
        print("4. Practica 4")
        print("5. Practica 5")
        print("6. Practica 6")
        print("7. Practica 7")
        print("8. Salir de la Plataforma")
        print("==================================================")

        opcion = input("Elige la practica a revisar: ")

        if opcion == "1": submenu_practica_1()
        elif opcion == "2": submenu_practica_2()
        elif opcion == "3": submenu_practica_3()
        elif opcion == "4": submenu_practica_4()
        elif opcion == "5": submenu_practica_5()
        elif opcion == "6": submenu_practica_6()
        elif opcion == "7": submenu_practica_7()
        elif opcion == "8":
            limpiar_pantalla()
            print("\nPlataforma cerrada con exito.\n")
            break
        else:
            input("Opcion no valida. Presiona ENTER para intentar de nuevo...")

if __name__ == "__main__":
    menu_principal()