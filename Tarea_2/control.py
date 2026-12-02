
# Reto 5: Gestion de voltaje en banco de baterias

chequeo_baterias = True
voltios = 20.0
lecturas = 0
max_lecturas = 20

while chequeo_baterias and lecturas < max_lecturas:
    if voltios > 30:
        print("PELIGRO: Sobretension extrema")
        chequeo_baterias = False
    elif voltios < 21:
        print("Proteccion por descarga")
        voltios += 1.0
    elif voltios <= 27.5:
        print("Sistema operativo en flotacion")
        voltios += 0.2
    else:
        print("Disipador termico activado")
        voltios -= 1.5

    lecturas += 1
    print("Lectura:", lecturas)
    print("Voltaje:", round(voltios, 2), "V")

print("Fin del monitoreo")
