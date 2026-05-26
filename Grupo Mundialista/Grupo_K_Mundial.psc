Algoritmo Grupo_K_Mundial
	
	Dimension equipos[4]
	Dimension puntos[4]
	
	equipos[1] <- "Portugal"
	equipos[2] <- "Colombia"
	equipos[3] <- "Uzbekistan"
	equipos[4] <- "RD Congo"
	
	Para i <- 1 Hasta 4 Hacer
		puntos[i] <- 0
	FinPara
	
	Para i <- 1 Hasta 3 Hacer
		
		inicio <- i + 1
		
		Para j <- inicio Hasta 4 Hacer
			
			Escribir "----------------------------"
			Escribir "Partido: ", equipos[i], " vs ", equipos[j]
			
			Escribir "Goles de ", equipos[i]
			Leer goles1
			
			Escribir "Goles de ", equipos[j]
			Leer goles2
			
			Si goles1 > goles2 Entonces
				
				puntos[i] <- puntos[i] + 3
				
			Sino
				
				Si goles2 > goles1 Entonces
					
					puntos[j] <- puntos[j] + 3
					
				Sino
					
					puntos[i] <- puntos[i] + 1
					puntos[j] <- puntos[j] + 1
					
				FinSi
				
			FinSi
			
		FinPara
		
	FinPara
	
	// ORDENAR TABLA
	Para i <- 1 Hasta 3 Hacer
		
		Para j <- i + 1 Hasta 4 Hacer
			
			Si puntos[j] > puntos[i] Entonces
				
				aux <- puntos[i]
				puntos[i] <- puntos[j]
				puntos[j] <- aux
				
				auxEquipo <- equipos[i]
				equipos[i] <- equipos[j]
				equipos[j] <- auxEquipo
				
			FinSi
			
		FinPara
		
	FinPara
	
	Escribir " "
	Escribir "===== TABLA DE POSICIONES ====="
	
	Para i <- 1 Hasta 4 Hacer
		
		Escribir i, ". ", equipos[i], " - ", puntos[i], " puntos"
		
	FinPara
	
	Escribir " "
	Escribir "CLASIFICADOS A LA SIGUIENTE FASE:"
	Escribir "1. ", equipos[1]
	Escribir "2. ", equipos[2]
	
FinAlgoritmo