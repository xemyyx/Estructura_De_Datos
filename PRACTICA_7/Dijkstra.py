grafo = {
    0: {1: 9, 4: 6},
    1: {0: 9, 3: 8},
    2: {4: 5, 5: 6},
    3: {1: 8, 5: 1, 7: 7},
    4: {0: 6, 2: 5, 6: 3},
    5: {2: 6, 3: 1},
    6: {4: 3, 7: 2},
    7: {3: 7, 6: 2}
}

def dijkstra_practica(grafo, inicio):
    costos = {}
    padres = {}
    visitados = {}

    for nodo in grafo:
        costos[nodo] = float('inf')
        padres[nodo] = -1
        visitados[nodo] = False

    costos[inicio] = 0

    for i in range(len(grafo)):

        nodo_actual = None
        menor_costo = float('inf')

        for nodo in grafo:
            if visitados[nodo] == False and costos[nodo] < menor_costo:
                menor_costo = costos[nodo]
                nodo_actual = nodo

        if nodo_actual == None:
            break

        visitados[nodo_actual] = True

        for vecino, peso in grafo[nodo_actual].items():

            if visitados[vecino] == False:

                nuevo_costo = costos[nodo_actual] + peso

                if nuevo_costo < costos[vecino]:
                    costos[vecino] = nuevo_costo
                    padres[vecino] = nodo_actual

    print("Vertex | Known | Cost | Path")

    for nodo in sorted(grafo.keys()):
        if visitados[nodo] == True:
            conocido = 'T'
        else:
            conocido = 'F'

        print(f"{nodo:<6} | {conocido:<5} | {costos[nodo]:<4} | {padres[nodo]:<4}")

    print("\nCaminos:")
    for nodo in sorted(grafo.keys()):
        camino = []
        actual = nodo

        while actual != -1:
            camino.insert(0, str(actual))
            actual = padres[actual]

        print(" ".join(camino))

dijkstra_practica(grafo, 0)