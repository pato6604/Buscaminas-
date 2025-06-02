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

# CHEQUEA QUE LA CELDA ESTE DENTRO DEL TABLERO
def es_pos_valida (tablero: list[list[int]], celda: tuple[int,int]) -> bool:
    # REQUIERE CELDA ES INDEX
    filas_tablero:int = len(tablero)-1
    columnas_tablero:int = len(tablero[0])

    x: int = celda[0]
    y: int = celda[1]
            
    if y < 0 or y > columnas_tablero:
        return False
    if x < 0 or x > filas_tablero:
        return False
    return True

def calcular_numeros(tablero: list[list[int]]) -> None:
    # DEVUELVE LA CANTIDAD DE BOMBAS ADYACENTES DE UNA CELDA
    def cant_bombas (tablero: list[list[int]], celda: tuple[int,int]) -> int: 
        # requiere que celda pertenece a tablero y sea el indice
        
        # list_posiciones: list[tuple[int,int]] = [
        #     (x-1,y-1), 
        #     (x-1,y), 
        #     (x-1,y+1), 
        #     (x,y-1),
        #     (x,y+1), 
        #     (x+1,y-1), 
        #     (x+1,y),
        #     (x+1,y+1)
        # ]
        
        cant_bombas: int = 0
        x:int = celda[0] 
        y: int = celda[1] 
        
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
                tablero[fila][col] = cant_bombas(tablero, (fila-1, col-1))
    return

def crear_tablero_visible (filas:int, columnas: int) -> list[list[str]]:

    tablero_visible: list[list[str]] = []

    for fila in range(filas):
        tablero_visible.append([])
        for col in range(columnas):
            tablero_visible[fila].append(VACIO)

    return tablero_visible
                
def crear_juego(filas:int, columnas:int, minas:int) -> EstadoJuego:

    res: EstadoJuego = {
        "filas": filas,
        "columnas":columnas,
        "minas": minas,
        "tablero": colocar_minas(filas,columnas,minas),
        "tablero_visible": crear_tablero_visible(filas, columnas),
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

    tablero_visible: list[list[int]] = estado['tablero_visible']

    if estado['tablero_visible'][fila][columna] == VACIO:
        tablero_visible[fila][columna] = BANDERA
        estado['tablero_visible'] = tablero_visible
        return
    if estado['tablero_visible'][fila][columna] == BANDERA:
        estado['tablero_visible'][fila][columna] = VACIO    
        return
    
# REVELA LA CELDA Y SI ES CERO AGREGA LA COORDENADA A UNA LISTA DE PARAMETRO PARA QUE RECORRA ESAS COORDENADAS RECURSIVAMENTE
def celdas_adyacentes (estado: EstadoJuego, celda:tuple[int,int], lista_ceros: list[tuple[int,int]]) -> None:
    # requiere celda y lista de ceros sean coordenadas de tipo indice
    tablero = estado['tablero']
    tablero_visible = estado['tablero_visible']
    x = celda[0]
    y = celda[1]

    list_posiciones: list[tuple[int,int]] = [
        (x-1,y-1), 
        (x-1,y), 
        (x-1,y+1), 
        (x,y-1),
        (x,y+1), 
        (x+1,y-1), 
        (x+1,y),
        (x+1,y+1)
        ]

    for coords in list_posiciones:
        if es_pos_valida(tablero, coords) and tablero_visible[coords[0]][coords[1]] != VACIO:
            list_posiciones.remove(coords)
        if es_pos_valida(tablero, coords) and (tablero[coords[0]][coords[1]] == 0):
            lista_ceros.append(coords)
            if tablero_visible[coords[0]][coords[1]] == VACIO:
                tablero_visible[coords[0]][coords[1]] = str(tablero[coords[0]][coords[1]])
        if es_pos_valida(tablero, coords) and (tablero[coords[0]][coords[1]] > 0):
            tablero_visible[coords[0]][coords[1]] = str(tablero[coords[0]][coords[1]])
            

# REVELA LOS NUMEROS ADYACENTES A LAS BOMBAS Y LOS CAMINOS DE CEROS RECURSIVAMENTE
def descubir_celdas_ceros (estado: EstadoJuego, celda: tuple[int,int]) -> None :
    # requiere celda es posicion de tipo index, lo mismo lista_ceros
    
    lista_ceros: list[tuple[int,int]] = []

    celdas_adyacentes(estado, celda, lista_ceros) # mete las posiciones de los 0 adyacentes y descubre las celdas 
    
    for celda in lista_ceros:
        descubir_celdas_ceros(estado, celda)

# SI LA CELDA ES BOMBA, LA REVELA
# SI LA CELDA ES UN NUMERO, LO REVELA
# SI ES 0, REVELA LOS 0 ADYACENTES Y LOS NUMEROS CON BOMBA ADYACENTE
def descubrir_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    # fila y columna son indices
    # requiere que la celda de tablero_visible este VACIA
    
    celda_invisible = estado['tablero'][fila][columna]
    
    if celda_invisible == -1:
        estado["tablero_visible"][fila][columna] = BOMBA
    if celda_invisible > 0:
        estado["tablero_visible"][fila][columna] = str(celda_invisible)
    if celda_invisible == 0:
        estado['tablero_visible'][fila][columna] = "0"
        descubir_celdas_ceros(estado, (fila, columna))
    return

def verificar_victoria(estado: EstadoJuego) -> bool:
    sumatoria: int = 0
    celdas_a_descubrir: int = (estado['filas'] * estado['columnas']) - estado["minas"]

    for fila in estado["tablero_visible"]:
        for celda in fila:
            if celda != BANDERA and celda != BOMBA and celda != VACIO:
                sumatoria += 1
        
    if celdas_a_descubrir == sumatoria:
        return True
    else: 
        return False


estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1,1],
                [1,1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }

def reiniciar_juego(estado: EstadoJuego) -> None:
    estado['juego_terminado'] = False
    # verificar que sea distinta con fun auxiliar
    estado['tablero'] = colocar_minas(estado['filas'], estado['columnas'], estado['minas'])
    estado['tablero_visible'] = crear_tablero_visible(estado['filas'], estado['columnas'])
    return

def guardar_estado(estado: EstadoJuego, ruta_directorio: str) -> None:
    return

def cargar_estado(estado: EstadoJuego, ruta_directorio: str) -> bool:
    return False