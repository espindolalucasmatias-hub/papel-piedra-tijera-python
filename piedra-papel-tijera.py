
from tkinter import W


nombre1 = input("Hola Jugador numero 1 ¿Como te llamas? ")
nombre2 = input("Hola Jugador numero 2 ¿Como te llamas? ")

print(f"¡Bien arrancamos! {nombre1} y {nombre2}!")

while True:

 jugadorN1 = input(f"{nombre1},¿Que eliges? Pierdra, Papel o Tijera? ").lower()
 jugadorN2 = input(f"{nombre2},¿Que eliges? Pierdra, Papel o Tijera? ").lower()

 condicion1 = jugadorN1 == "piedra" and jugadorN2 == "tijera" 
 condicion2 = jugadorN1 == "tijera" and jugadorN2 == "papel"
 condicion3 = jugadorN1 == "papel" and jugadorN2 == "piedra"

 if jugadorN1 == jugadorN2 :
    print("¡Lo siento hay un empate!")
 elif condicion1 or condicion2 or condicion3 : 
    print('¡Ha ganado:', nombre1)
    break
 else:
    print('Ha ganado:', nombre2)
    break
 
 seguir = input("Quieren jugar otra ronda? (si/no): ").lower()
 if seguir != "si":
   print("¡Gracias por jugar!")
   break
   


