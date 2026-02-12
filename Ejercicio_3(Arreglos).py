Cadena = "Parangaricutimicuaro"

arreglo_minusculas = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','w','y','z']

arreglo_mayusculas = []

for i in arreglo_minusculas:
    minusculas_cadena = arreglo_minusculas.count (Cadena)
    minusculas_conteo = Cadena.count(i)
    arreglo_mayusculas.append(i.upper())
    if minusculas_conteo != 0:
        print("Esta letra tiene:",i,minusculas_conteo)

for c in arreglo_mayusculas:
    mayusculas_cadena = arreglo_mayusculas.count (Cadena)
    mayusculas_conteo = Cadena.count(c)
    if mayusculas_conteo != 0:
        print("Esta letra tiene:",c,mayusculas_conteo)