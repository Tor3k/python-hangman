import random
opcion = ''
def menu():
    opcion = int(input('''
                       ----- AHORCADO -----
                       Acertar en menos de 15 intentos
                       Elegir una opcion
                       1.- Animales
                       2.- Frutas
                       3.- Paises
                       4.- Salir del juego
                       
                       '''))
    return opcion
def op1():
    palabras = ('perro', 'gato', 'caballo', 'elefante', 'jirafa')
    palabra = random.choice(palabras)
    return palabra

def op2():
    palabras = ('manzana', 'pera', 'platano', 'uva')
    palabra = random.choice(palabras)
    return palabra

def op3():
    palabras = ('chile', 'argentina', 'peru', 'brasil')
    palabra = random.choice(palabras)
    return palabra

def acertadas(letra, palabra, letras_usadas):
    if len(letra) == 1:
        for caracter in palabra:
            if caracter in letras_usadas:
                print(caracter, end=' ')
            else:
                print('_', end=' ') 
        print()
    else:
        print('Ingresar solo 1 letra')
def jugar (palabra):
    contador = 10
    letras_usadas = []
    while True:
        letra = input('\nINGRESA UNA LETRA: ').lower().strip()
        if letra in letras_usadas:
            print("Esa letra ya fue usada")
            continue
        letras_usadas.append(letra)
        if letra not in palabra:
            contador -= 1
        acertadas(letra, palabra, letras_usadas)
        if letra not in letras_usadas:
            contador -= 1
        print('Te quedan: ', contador ,'intentos')
        gano = True
        for l in palabra:
            if l not in letras_usadas:
                gano = False
        if gano:
            print('\nGANASTE, la palbra era', palabra)
            break
        if contador == 0:
            print ('Perdiste')
            break
while opcion != 4:
    opcion = menu()
    if opcion == 1:
        palabra = op1() 
        jugar(palabra)
    if opcion == 2:
        palabra = op2() 
        jugar(palabra)
    if opcion == 3:
        palabra = op3() 
        jugar(palabra)
       