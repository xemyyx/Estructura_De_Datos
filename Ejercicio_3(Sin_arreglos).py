cadena = "Parangaricutirimicuaro"

abecedario = "a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"
abecedario_mayus = "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"

for letra in abecedario:
    conteo = cadena.count (letra)
    if conteo > 0:
        print(f"letras minusculas {letra}: {conteo}")
else:
    for letra_mayus in abecedario_mayus:
        conteo_mayus = cadena.count (letra_mayus)
        if conteo_mayus > 0:
            print(f"letras mayusculas {letra_mayus}: {conteo_mayus}")