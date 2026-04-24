#Desafio 1: Modificar tercer y cuarto input para que aparezcan nombres
#Desafio 2: Bucle While para que se repita
#Desafio 3: minusculas en los inputs de jugador1 y jugador2

nombre1 = input("Jugador numero 1 ingrese su nombre: ").upper()
nombre2 = input("Jugador numero 2 ingrese su nombre: ").upper()

ganajugador1 = 0
ganajugador2 = 0
contadorpartidas = 0

while contadorpartidas < 5:

    jugador1 = input(f"Hola {nombre1} ¿que eliges? ¿Piedra, papel o tijeras?: ").upper()
    jugador2 = input(f"Hola {nombre2}, ¿que eliges? ¿Piedra, papel o tijeras?: ").upper()

    condicion1 = jugador1 == "PIEDRA" and jugador2 == "TIJERAS"
    condicion2 = jugador1 == "PAPEL" and jugador2 == "PIEDRA"
    condicion3 = jugador1 == "TIJERAS" and jugador2 == "PAPEL"

    if jugador1 == jugador2:
        print("Ha sido un empate")
    elif condicion1 or condicion2 or condicion3:
        print("Punto para: ", nombre1)
        ganajugador1 += 1
        if ganajugador1 == 3:
            break
    else:
        print("Punto para: ", nombre2)
        ganajugador2 += 1
        if ganajugador2 == 3:
            break
    print("El marcador parcial es :", nombre1, ganajugador1, "VS" , ganajugador2 ,nombre2 )
    contadorpartidas += 1
    
if ganajugador1 > ganajugador2:
    print("El ganador es :", nombre1)
    print("El marcador final es :", nombre1, ganajugador1, "VS" , ganajugador2 ,nombre2)
elif ganajugador1 < ganajugador2:
    print("EL ganador es: ", nombre2)
    print("El marcador final es :", nombre1, ganajugador1, "VS" , ganajugador2 ,nombre2)
else:
    print("El juego termino empatado")
    print("El marcador final es :", nombre1, ganajugador1, "VS" , ganajugador2 ,nombre2)


    