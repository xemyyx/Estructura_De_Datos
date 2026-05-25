import pandas as pd
df = pd.read_csv('./Housing.csv')

# Para la media:
lista = list(df['price'])
media = sum(lista) / len(lista)
print(f"La media es: {media}")

# Para la moda:
frecuencias = {}
for p in lista:
    if p in frecuencias:
        frecuencias[p] += 1
    else:
        frecuencias[p] = 1

moda = lista[0]
max_votos = 0

for precio, conteo in frecuencias.items():
    if conteo > max_votos:
        max_votos = conteo
        moda = precio

print(f"La moda es: {moda}")






