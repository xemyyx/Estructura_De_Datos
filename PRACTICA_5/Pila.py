class Pila:
    # CORRECCIÓN: Doble guion bajo en __init__
    def __init__(self):
        self.lista = []
        self.top = 0

    def push(self, dato):
        self.lista.append(dato)
        self.top += 1

    def pop(self):
        if not self.is_empty():
            self.top -= 1
            return self.lista.pop()
        return None

    def is_empty(self):
        return self.top == 0

    def size(self):
        return self.top

class Cola:
    # CORRECCIÓN: Doble guion bajo en __init__
    def __init__(self):
        self.items = []

    def enqueue(self, dato):
        self.items.append(dato)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

def elementos(datos, cola):
    for d in datos:
        cola.enqueue(d)

def comparar(cola):
    if cola.is_empty():
        return None

    temp_lista = []
    while not cola.is_empty():
        temp_lista.append(cola.dequeue())

    valor_minimo = min(temp_lista)

    for elemento in temp_lista:
        cola.enqueue(elemento)

    return valor_minimo

def encolado_y_desencolado(cola, pila):
    while not cola.is_empty():
        menor_actual = comparar(cola)
        encontrado = False
        vueltas = cola.size()

        for _ in range(vueltas):
            frente = cola.dequeue()
            if frente == menor_actual and not encontrado:
                pila.push(frente)
                encontrado = True
            else:
                cola.enqueue(frente)

if __name__ == "__main__":
    lista_dulces = [
        12500.5, 11890.0, 13010.35, 14100.0, 13650.8, 14999.99,
        15800.0, 16250.25, 15120.0, 14780.4, 13999.0, 15550.75
    ]
    cola_1 = Cola()
    pila_1 = Pila()

    elementos(lista_dulces, cola_1)
    encolado_y_desencolado(cola_1, pila_1)

    print("la Pila ordenada")
    for i, valor in enumerate(pila_1.lista):
        print(f"Posición {i} (Pila): {valor}")