from collections import deque

Grafo = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

def ejecutar_cola(grafo, inicio):
    vistos = []
    cola = deque([inicio])
    while cola:
        print(f"Cola: {list(cola)}")
        nodo_actual = cola.popleft()
        if nodo_actual not in vistos:
            vistos.append(nodo_actual)
            cola.extend(grafo[nodo_actual])
    return vistos

resultado = ejecutar_cola(Grafo, 'A')
print("Lista ordenada:")
print(resultado)



