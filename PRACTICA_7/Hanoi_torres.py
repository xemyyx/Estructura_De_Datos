def torres_hanoi(n, origen, destino, apoyo):
    if n == 1:
        print(f"Mover disco 1 de {origen} a {destino}")
        return

    torres_hanoi(n - 1, origen, apoyo, destino)

    print(f"Mover disco {n} de {origen} a {destino}")

    torres_hanoi(n - 1, apoyo, destino, origen)

print("Pasos para resolver las Torres de Hanoi (5 discos):")
print("-" * 40)
torres_hanoi(5, 'A', 'C', 'B')