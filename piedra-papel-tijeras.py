nombre1 = input("Jugador numero 1 ingrese su nombre: ")
nombre2 = input("Jugador numero 2 ingrese su nombre: ")

jugador1 = input("Hola jug 1 ¿que eliges? ¿Piedra, papel o tijeras?: ")
jugador2 = input("Hola jug 2 ¿que eliges? ¿Piedra, papel o tijeras?: ")

condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
condicion2 = jugador1 == "papel" and jugador2 == "piedra"
condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

if jugador1 == jugador2:
    print("Ha sido un empate")
elif condicion1 or condicion2 or condicion3:
    print("Ha ganado: ", nombre1)
else:
    print("Ha ganado: ", nombre2)