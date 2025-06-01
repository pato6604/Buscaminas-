import random
from typing import Any
import os

# Constantes para dibujar
BOMBA = chr(128163)  # simbolo de una mina
BANDERA = chr(127987)  # simbolo de bandera blanca
VACIO = " "  # simbolo vacio inicial

# Tipo de alias para el estado del juego
EstadoJuego = dict[str, Any]

def existe_archivo(ruta_directorio: str, nombre_archivo:str) -> bool:
    """Chequea si existe el archivo en la ruta dada"""
    return os.path.exists(os.path.join(ruta_directorio, nombre_archivo))

def colocar_minas(filas:int, columnas: int, minas:int) -> list[list[int]]:

    tablero:list[list[int]] = []

    # inicializa el tablero con todo 0
    def crear_tablero_de_ceros (filas:int, columnas: int) -> list[list[int]]:
        for fila in range(filas):
            tablero.append([])
            for col in range(columnas):
                tablero[fila].append(0)
        return tablero
    
    crear_tablero_de_ceros(filas, columnas)

    minas_en_tablero = 0

    # pone las bombas
    while minas_en_tablero != minas:
        # agarra los indices de forma aleatoria
        fila_random:int = random.randint(0,filas-1) 
        col_random:int = random.randint(0,columnas-1)
        
        if tablero[fila_random][col_random] == 0:
            tablero[fila_random][col_random] = -1
            minas_en_tablero += 1

    return tablero

def calcular_numeros(tablero: list[list[int]]) -> None:

    # DEVUELVE LA CANTIDAD DE BOMBAS ADYACENTES DE UNA CELDA
    def cant_bombas (tablero: list[list[int]], celda: tuple[int,int]) -> int: 
        # requiere que celda pertenece a tablero
        
        cant_bombas: int = 0
        x:int = celda[0] 
        y: int = celda[1] 
        
        # CHEQUEA QUE LA CELDA ESTE DENTRO DEL TABLERO
        def es_pos_valida (tablero: list[list[int]], celda: tuple[int,int]) -> bool:
            
            filas_tablero:int = len(tablero)-1
            columnas_tablero:int = len(tablero[0])-1

            x: int = celda[0]
            y: int = celda[1]
            
            if y < 0 or y > columnas_tablero:
                return False
            if x < 0 or x > filas_tablero:
                return False
            return True
        
        # fila arriba
        if es_pos_valida(tablero, (x-1, y-1)) and (tablero[x-1][y-1] == -1):
            cant_bombas += 1
        if es_pos_valida(tablero, ( x-1, y)) and (tablero[x-1][y] == -1):
            cant_bombas += 1
        if es_pos_valida(tablero, ( x-1, y+1)) and (tablero[x-1][y+1] == -1):
            cant_bombas += 1
            
        #fila actual
        if es_pos_valida(tablero, ( x, y-1)) and (tablero[x][y-1] == -1):
            cant_bombas += 1
        if es_pos_valida(tablero, ( x, y+1)) and (tablero[x][y+1] == -1):
            cant_bombas += 1
            
        # fila abajo
        if es_pos_valida(tablero, (x+1, y-1)) and (tablero[x+1][y-1] == -1):
            cant_bombas += 1
        if es_pos_valida(tablero, (x+1, y)) and (tablero[x+1][y] == -1):
            cant_bombas += 1
        if es_pos_valida(tablero, (x+1, y+1)) and (tablero[x+1][y+1] == -1):
            cant_bombas += 1
            
        return cant_bombas
        
    for fila in range(len(tablero)):
        for col in range(len(tablero)):
            if tablero[fila][col] != -1:
                tablero[fila][col] = cant_bombas(tablero, (fila, col))
    return

def crear_juego(filas:int, columnas:int, minas:int) -> EstadoJuego:

    tablero_visible: list[list[str]] = []

    def crear_tablero_visible (filas:int, columnas: int) -> None:
            for fila in range(filas):
                tablero_visible.append([])
                print(tablero_visible)
                for col in range(columnas):
                    tablero_visible[fila].append(VACIO)

    crear_tablero_visible(filas, columnas)

    res: EstadoJuego = {
        "filas": filas,
        "columnas":columnas,
        "minas": minas,
        "tablero": colocar_minas(filas,columnas,minas),
        "tablero_visible": tablero_visible,
        "juego_terminado": False
    }
    
    return res

def obtener_estado_tablero_visible(estado: EstadoJuego) -> list[list[str]]:
    return estado["tablero_visible"]

def marcar_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    # fila y columna es por indice**
    # celda = estado[fila][columna]
    # modifica estado
    # si la celda seleccionada es bandera, asignale vacio, y si es vacio asignale bandera
    # asegura que ninguna otra celda cambia de valor
    return


def descubrir_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    return


def verificar_victoria(estado: EstadoJuego) -> bool:
    return True


def reiniciar_juego(estado: EstadoJuego) -> None:
    return


def guardar_estado(estado: EstadoJuego, ruta_directorio: str) -> None:
    return


def cargar_estado(estado: EstadoJuego, ruta_directorio: str) -> bool:
    return False