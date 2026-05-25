def encue(queue, elemento):
    queue.append(elemento)

def deque(queue):
    if len(queue) > 0:
        queue.pop(0)

def peek(queue):
    return queue[0]

def is_empty(queue):
    if queue == []:
        return True
    else:
        return False

def size(queue):
    return len(queue)

def retiros(lista, lista2):
    if not is_empty(lista) and not is_empty(lista2):
        r = lista[0] - lista2[0]
        deque(lista)
        deque(lista2)
        encue(lista, r)

def deposito(lista, lista2):
    if not is_empty(lista) and not is_empty(lista2):
        d = lista[0] + lista2[0]
        deque(lista)
        deque(lista2)
        encue(lista, d)

saldo = []
retiro = []
depositos = []

encue(saldo, 1000)
encue(saldo, 1000)
encue(saldo, 1000)
encue(saldo, 1000)
encue(saldo, 1000)

encue(retiro, 500)
encue(retiro, 500)
encue(retiro, 500)
encue(retiro, 500)
encue(retiro, 500)

encue(depositos, 300)
encue(depositos, 300)
encue(depositos, 300)
encue(depositos, 300)
encue(depositos, 300)

retiros(saldo, retiro)
retiros(saldo, retiro)
retiros(saldo, retiro)
retiros(saldo, retiro)
retiros(saldo, retiro)

print(saldo)

deposito (saldo, depositos)
deposito (saldo, depositos)
deposito (saldo, depositos)
deposito (saldo, depositos)
deposito (saldo, depositos)

print(saldo)