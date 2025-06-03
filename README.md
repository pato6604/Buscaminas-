- hay bugs en ejercicio 6
- verificar bomba
- reiniciar debe verificar qu tableros distintos
- ej 5 falta no podes poner bandera si el juego termino
- falta booleano de ganar en el 6

- casos de test

ej 1:
    - cant minas correcta
    - que sean solo 1s y 0s
    - cuadrada y no cuadrada
    - 9x9 celdas y 80 bombas que no se rompa
    
ej 2:
    - casos de test calcular numeros

aux del 2 - verificar que el tablero tenga las dimensiones correctas
ej 3:
    - estado de tablero_visible tiene todos vacios
    - verificar que el tablero_visible tenga las dimensiones correctas

ej 4:
    verifica que los estados son iguales

ej 5:
    - asegura que solo cambia la celda del parametro
    - si la celda es vacia, ponele bandera, sino sacala
    - asegura que no podes poner bandera si juego terminado
ej 6:
    - asegura que si juego terminado no podes revelar mas celdas
    - asegura que revela las bombas y los otros no(estado_visible) al juego terminado = True
    - si celdas descubiertas juego terminado = True
    - 
    - lo de recursion

ej 7:
    booleando que ganas si todas celdas descubiertas

ej 8:
    juego termiando = false
    que el tablero generado sea distinto
    todas las celdas visibles sean vacias

OBS:
    CALCULAR_NUMEROS AHORA DEVUELVE EL TABLERO, NO CAMBIA LA ESPECIFICACION

comandos para el coverage:
    python -m coverage run --branch -m unittest tests_personales.py 
    python -m coverage report -m