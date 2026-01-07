import random
numero_secreto = random.randint(0,50)
cantidad_intentos = 0
cantidad_max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el numero secreto")

while not adivinado and cantidad_intentos < cantidad_max_intentos:
    numero = int(input("Introduce un numero del 1 al 49: "))
    if numero == numero_secreto:
        print ("Adivinaste el numero secreto, te felicito!")
        adivinado = True
    elif numero < numero_secreto:
        print ("El numero es mayor al ingresado")
    else: 
        print("El numero es menor al ingresado")
    cantidad_intentos +=1 

if not cantidad_intentos < cantidad_max_intentos:
    print ("Game over, se te acabaron los intentos :( ")