

import random


def obtener_palabras_secretas() -> str:
    palabras=['pyhton', 'javascript', 'java', 'angular', 'django', 'tensoflow', 'react', 'typescript', 'git', 'flask']
    return random.choice(palabras) 

def mostrar_progreso(palabra_secreta, letras_adivinadas):
    adivinado = ''

    for letra in palabra_secreta:
        if letra in letras_adivinadas:
            adivinado += letra
        else:
            adivinado += "_"

    return adivinado        
            


def juego_ahorcado():
    palabra_secreta = obtener_palabras_secretas()
    letras_adivinadas = []
    intentos = 5
    juego_terminado = False

    print("Bienvenido al juego del ahorcado")
    print(f"Tienes {intentos} para adivinar la palabra secreta")
    print(mostrar_progreso(palabra_secreta, letras_adivinadas), "La cantidad de letras de la palabra secreta es:", len(palabra_secreta))

    while not juego_terminado and intentos > 0:
        adivinanza = input("Intruduce una letra: ").lower()

        if len (adivinanza) != 1 or not adivinanza.isalpha():
            print("Por favor digite una letra valida.")
        elif adivinanza in letras_adivinadas:
            print("Ya has utilizado esta letra :)")
        else:
            letras_adivinadas.append(adivinanza)

            if adivinanza in palabra_secreta:
                print(f"Muy bien sigue asi, la letra '{adivinanza}' esta presente en la palbra ")
            else:
                intentos -= 1
                print(f"lo sineto, la letra '{adivinanza}' no esta presente en la palabra secreta")
                print(f"te quedan {intentos} intentos")

        progreso_actual = mostrar_progreso(palabra_secreta, letras_adivinadas)
        print(progreso_actual)

        if "_" not in progreso_actual:
            juego_terminado = True
            palabra_secreta = palabra_secreta.capitalize()
            print(f"Felicidades has completado el juego, la palabra secreta es '{palabra_secreta}'")

    if intentos == 0:
        palabra_secreta = palabra_secreta.capitalize()
        print(f"lo siento no has acertado, perdiste el juego la palabra secreta es '{palabra_secreta}'")

juego_ahorcado()