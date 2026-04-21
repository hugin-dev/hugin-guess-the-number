import random

intentos_facil = 10
intentos_dificil = 5

def jugar():
 
    volver_a_jugar = True
    intentos = 0


    while volver_a_jugar:

        numero_aleatorio = random.randint(1, 100)
        seleccion_dificultad = input("Selecciona tu dificultad: (facil, dificil) ").lower()

        match seleccion_dificultad:

            case "facil":
                intentos = intentos_facil                
            case "dificil":
                intentos = intentos_dificil
                print("Seleccionaste la opcion dificil")
            case _:
                print("Opción no válida, vuelve a intentarlo")
                continue

        
        while intentos > 0:
            print(f"Te quedan: {intentos} intentos")
            adivina_num = int(input("Adivina el num: "))
            if adivina_num == numero_aleatorio:
                print("Ganaste!")
                break
            elif adivina_num > numero_aleatorio:
                intentos-=1
                print("Numero muy alto, intenta nuevamente")
            else:
                intentos-=1
                print("Numero muy bajo, intenta nuevamente")

            if intentos == 0:
                print("Perdiste!")

        opcion = input("Quieres volver a jugar? (s/n) ").lower()

        if opcion == "n":

            print("Vuelve pronto")

            volver_a_jugar = False
            break



jugar()