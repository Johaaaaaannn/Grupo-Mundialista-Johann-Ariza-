
equipos = ["Portugal", "Colombia", "Uzbekistan", "RD Congo"]


puntos   = [0, 0, 0, 0]
jugados  = [0, 0, 0, 0]
ganados  = [0, 0, 0, 0]
empatados = [0, 0, 0, 0]
perdidos = [0, 0, 0, 0]
goles_favor  = [0, 0, 0, 0]
goles_contra = [0, 0, 0, 0]


def registrar_partido(indice1, indice2, goles1, goles2):
    
    jugados[indice1] = jugados[indice1] + 1
    jugados[indice2] = jugados[indice2] + 1

    
    goles_favor[indice1]  = goles_favor[indice1]  + goles1
    goles_favor[indice2]  = goles_favor[indice2]  + goles2
    goles_contra[indice1] = goles_contra[indice1] + goles2
    goles_contra[indice2] = goles_contra[indice2] + goles1

    
    if goles1 > goles2:
        ganados[indice1]  = ganados[indice1]  + 1
        perdidos[indice2] = perdidos[indice2] + 1
        puntos[indice1]   = puntos[indice1]   + 3
        print(equipos[indice1], "gano el partido!")
    elif goles2 > goles1:
        # Gana equipo 2
        ganados[indice2]  = ganados[indice2]  + 1
        perdidos[indice1] = perdidos[indice1] + 1
        puntos[indice2]   = puntos[indice2]   + 3
        print(equipos[indice2], "gano el partido!")
    else:
        
        empatados[indice1] = empatados[indice1] + 1
        empatados[indice2] = empatados[indice2] + 1
        puntos[indice1]    = puntos[indice1]    + 1
        puntos[indice2]    = puntos[indice2]    + 1
        print("Empate entre", equipos[indice1], "y", equipos[indice2])


def mostrar_tabla():
    
    orden = [0, 1, 2, 3]

    
    for i in range(len(orden) - 1):
        for j in range(len(orden) - 1 - i):
            if puntos[orden[j]] < puntos[orden[j + 1]]:
                
                temp = orden[j]
                orden[j] = orden[j + 1]
                orden[j + 1] = temp

    print()
    print("=" * 65)
    print("   TABLA DE POSICIONES - GRUPO K - MUNDIAL 2026")
    print("=" * 65)
    print("Pos  Equipo           PJ  G   E   P   GF  GC  DIF  PTS")
    print("-" * 65)

    posicion = 1
    for i in orden:
        diferencia = goles_favor[i] - goles_contra[i]
        print(posicion, "   ",
              equipos[i].ljust(15),
              str(jugados[i]).center(4),
              str(ganados[i]).center(4),
              str(empatados[i]).center(4),
              str(perdidos[i]).center(4),
              str(goles_favor[i]).center(4),
              str(goles_contra[i]).center(4),
              str(diferencia).center(5),
              str(puntos[i]).center(4))
        posicion = posicion + 1

    print("=" * 65)
    print()
    print("Los dos primeros clasifican a octavos de final")
    print()


print("=" * 50)
print("  GESTOR DE RESULTADOS - GRUPO K")
print("  COPA MUNDIAL FIFA 2026")
print("=" * 50)
print()
print("Equipos del grupo:")
print("0 -", equipos[0])
print("1 -", equipos[1])
print("2 -", equipos[2])
print("3 -", equipos[3])
print()


print("--- JORNADA 1 ---")
print("Partido 1:", equipos[0], "vs", equipos[3])
goles_portugal = int(input("Goles de Portugal: "))
goles_rdcongo  = int(input("Goles de RD Congo: "))
registrar_partido(0, 3, goles_portugal, goles_rdcongo)

print()
print("Partido 2:", equipos[1], "vs", equipos[2])
goles_colombia    = int(input("Goles de Colombia: "))
goles_uzbekistan  = int(input("Goles de Uzbekistan: "))
registrar_partido(1, 2, goles_colombia, goles_uzbekistan)

print()
print("--- JORNADA 2 ---")
print("Partido 3:", equipos[0], "vs", equipos[2])
goles_portugal   = int(input("Goles de Portugal: "))
goles_uzbekistan = int(input("Goles de Uzbekistan: "))
registrar_partido(0, 2, goles_portugal, goles_uzbekistan)

print()
print("Partido 4:", equipos[1], "vs", equipos[3])
goles_colombia = int(input("Goles de Colombia: "))
goles_rdcongo  = int(input("Goles de RD Congo: "))
registrar_partido(1, 3, goles_colombia, goles_rdcongo)

print()
print("--- JORNADA 3 ---")
print("Partido 5:", equipos[0], "vs", equipos[1])
goles_portugal = int(input("Goles de Portugal: "))
goles_colombia = int(input("Goles de Colombia: "))
registrar_partido(0, 1, goles_portugal, goles_colombia)

print()
print("Partido 6:", equipos[2], "vs", equipos[3])
goles_uzbekistan = int(input("Goles de Uzbekistan: "))
goles_rdcongo    = int(input("Goles de RD Congo: "))
registrar_partido(2, 3, goles_uzbekistan, goles_rdcongo)


mostrar_tabla()