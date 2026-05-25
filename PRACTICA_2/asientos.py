asientos = [0,0,0,0,0,0], [0,0,0,0,0,0], [0,0,0,0,0,0], [0,0,0,0,0,0], [0,0,0,0,0,0], [0,0,0,0,0,0]
def reservar(i,j):
    if asientos [i-1][j-1] == 0:
        asientos [i-1][j-1] = 1
        print ("OK:Reservado")
    else:
        print ("Rechazo ocupado ")

def liberar (i,j):
    if asientos [i-1][j-1] == 1:
        asientos [i-1][j-1] = 0
        print ("OK: Liberado")
    else:
        print("RECHAZO: Ya libre")

def consultar (i,j):
    if asientos [i-1][j-1] == 1:
        print("ESTADO: Reservado")
    else:
        print("ESTADO: Libre")

print("Prueba 1:"); reservar(1, 1)
print("Prueba 2:"); reservar(1, 2)
print("Prueba 3:"); reservar(1, 1)
print("Prueba 4:"); consultar(1, 1)
print("Prueba 5:"); liberar(1, 1)
print("Prueba 6:"); liberar(1, 1)
print("Prueba 7:"); reservar(3, 4)
print("Prueba 8:"); reservar(6, 6)
print("Prueba 9:"); consultar(6, 6)
print("Prueba 10:"); reservar(2, 5)

contador = 0
for fila in asientos:
    for asiento in fila:
        if asiento == 1:
            contador += 1
print(f"El total de asientos reservados:{contador}")

def fila_mas_reservada():
    max_reservas = -1
    fila_ganadora = -1
    for i in range(len(asientos)):
        cont_fila = 0
        for x in range(len(asientos[i])):
            if asientos[i][x] == 1:
                cont_fila += 1
        if cont_fila > max_reservas:
            max_reservas = cont_fila
            fila_ganadora = i + 1

    return fila_ganadora

print("La fila con más reservas es la:", fila_mas_reservada())









