- hay bugs en ejercicio 6****
- verificar bomba
- ej 5 falta no podes poner bandera si el juego termino
- falta booleano de ganar en el 6!!!

- casos de test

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

comandos para el coverage:
    pip install coverage # instala coverage
    python -m coverage run --branch -m unittest tests_personales.py # crea el archivo coverage
    python -m coverage report -m # Imprime el coverage en consola

el 10 requiere 6 casos de test por lo menos, uno por cada if 