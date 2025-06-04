import random
from typing import Any
import os
from queue import Queue as Cola

c = Cola()





# Constantes para dibujar
BOMBA = chr(128163)  # simbolo de una mina
BANDERA = chr(127987)  # simbolo de bandera blanca
VACIO = " "  # simbolo vacio inicial

# Tipo de alias para el estado del juego
EstadoJuego = dict[str, Any]

# def existe_archivo(ruta_directorio: str, nombre_archivo:str) -> bool:
#     """Chequea si existe el archivo en la ruta dada"""
#     return os.path.exists(os.path.join(ruta_directorio, nombre_archivo))

# EJERCICIO 1 ------------------------------------------------------------------------------------

def colocar_minas(filas:int, columnas: int, minas:int) -> list[list[int]]:
    # FILAS Y COLUMNAS NO ES INDICE
    tablero:list[list[int]] = []

    # inicializa el tablero con todo 0
    def crear_tablero_de_ceros (filas:int, columnas: int) -> None:
    # FILAS Y COLUMNAS NO ES INDICE

        for fila in range(filas):
            tablero.append([])
            for col in range(columnas):
                tablero[fila].append(0)
        return 
    
    crear_tablero_de_ceros(filas, columnas)

    minas_en_tablero = 0

    # pone las bombas
    while minas_en_tablero != minas:
        # agarra los indices de forma aleatoria (una celda)
        fila_random:int = random.randint(0,filas-1) 
        col_random:int = random.randint(0,columnas-1)
        #agrega la bomba en la celda random
        if tablero[fila_random][col_random] == 0:
            tablero[fila_random][col_random] = -1
            minas_en_tablero += 1

    return tablero

# # CHEQUEA QUE LA CELDA ESTE DENTRO DEL TABLERO
def es_pos_valida (tablero: list[list[int]], celda: tuple[int,int]) -> bool:
    # REQUIERE CELDA ES INDEX
    filas_tablero:int = len(tablero)-1
    columnas_tablero:int = len(tablero[0])-1

    x: int = celda[0]
    y: int = celda[1]
            
    if y < 0 or y > columnas_tablero:
        return False
    if x < 0 or x > filas_tablero:
        return False
    return True

# # EJERCICIO 2 ------------------------------------------------------------------------------------

def calcular_numeros(tablero: list[list[int]]) -> list[list[int]]:
    # DEVUELVE LA CANTIDAD DE BOMBAS ADYACENTES DE UNA CELDA
    def cant_bombas (tablero: list[list[int]], celda: tuple[int,int]) -> int: 
        # requiere que celda pertenece a tablero y sea el indice
        
        cant_bombas: int = 0
        x:int = celda[0] 
        y: int = celda[1] 
        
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
        
        for coord in list_posiciones:
            if es_pos_valida(tablero, coord) and tablero[coord[0]][coord[1]] == -1:
                cant_bombas += 1
        
        return cant_bombas
        
    for fila in range(len(tablero)):
        # 0,2
        for col in range(len(tablero)):
            # 0,2
            if tablero[fila][col] != -1:
                tablero[fila][col] = cant_bombas(tablero, (fila, col))

    return tablero

def crear_tablero_visible (filas:int, columnas: int) -> list[list[str]]:

    tablero_visible: list[list[str]] = []

    for fila in range(filas):
        tablero_visible.append([])
        for col in range(columnas):
            tablero_visible[fila].append(VACIO)

    return tablero_visible
                
# EJERCICIO 3 ------------------------------------------------------------------------------------                
                
def crear_juego(filas:int, columnas:int, minas:int) -> EstadoJuego:

    res: EstadoJuego = {
        "filas": filas,
        "columnas":columnas,
        "minas": minas,
        "tablero": calcular_numeros(colocar_minas(filas, columnas, minas)),
        "tablero_visible": crear_tablero_visible(filas, columnas),
        "juego_terminado": False
    }
    
    return res

# EJERCICIO 4 ------------------------------------------------------------------------------------

def obtener_estado_tablero_visible(estado: EstadoJuego) -> list[list[str]]:
    return estado["tablero_visible"]

# EJERCICIO 5 ------------------------------------------------------------------------------------

def marcar_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    # fila y columna es por indice**
    # celda = estado[fila][columna]
    # modifica estado
    # si la celda seleccionada es bandera, asignale vacio, y si es vacio asignale bandera
    # asegura que ninguna otra celda cambia de valor

    tablero_visible: list[list[int]] = estado['tablero_visible']

    if estado['juego_terminado']:
        return

    if estado['tablero_visible'][fila][columna] == VACIO:
        tablero_visible[fila][columna] = BANDERA
        estado['tablero_visible'] = tablero_visible
        return
    if estado['tablero_visible'][fila][columna] == BANDERA:
        estado['tablero_visible'][fila][columna] = VACIO    
        return

# EJERCICIO 6 ---------------------------------------------------------------------------------
    
# REVELA LA CELDA SI ES NUMERO Y SI ES CERO AGREGA LA COORDENADA A UNA LISTA DE PARAMETRO PARA QUE RECORRA ESAS COORDENADAS RECURSIVAMENTE
# NO REVELA LOS CEROS!!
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
    
    # POR CADA CELDA ADYACENTE A LA CELDA SELECCIONADA...
    for coords in list_posiciones:
        # if es_pos_valida(tablero, coords) and (tablero[coords[0]][coords[1]] == 0):
        if (es_pos_valida(tablero, coords) and (tablero[coords[0]][coords[1]] == 0)) and tablero_visible[coords[0]][coords[1]] != '0':
            lista_ceros.append(coords)
        # SI ES POSICION VALIDA Y ES UN NUMERO, DESCUBRILO
        if es_pos_valida(tablero, coords) and (tablero[coords[0]][coords[1]] > 0):
            tablero_visible[coords[0]][coords[1]] = str(tablero[coords[0]][coords[1]])
        if celda in lista_ceros:
            lista_ceros.remove(celda)
    return
            
lista_ceros: list[tuple[int,int]] = []
cola_Ceros: Cola[Any] = Cola()


# REVELA LOS NUMEROS ADYACENTES A LAS BOMBAS Y LOS CAMINOS DE CEROS RECURSIVAMENTE
def descubir_celdas_ceros (estado: EstadoJuego, celda: tuple[int,int], lista_ceros: list[tuple[int,int]]) -> None :
    # requiere celda es posicion de tipo index, lo mismo lista_ceros
    
    estado['tablero_visible'][celda[0]][celda[1]] = "0"
    
    celdas_adyacentes(estado, celda, lista_ceros) # mete las posiciones de los 0 adyacentes y descubre las celdas 
    for celda in lista_ceros:
        descubir_celdas_ceros(estado, celda, lista_ceros)
    return

def todas_celdas_seguras_descubiertas(tablero:list[list[int]], tablero_visible:list[list[int]]) -> bool:
    for x in range(len(tablero_visible)):
        for y in range(len(tablero_visible[0])):
            # si encuentro uno que no es bomba cubierto devuelvo false, sino significa que todos estan descubiertos (true) 
            if tablero[x][y] != -1 and (tablero_visible[x][y] == BANDERA or tablero_visible[x][y] == VACIO):
                return False
    return True       

# SI LA CELDA ES BOMBA, LA REVELA
# SI LA CELDA ES UN NUMERO, LO REVELA
# SI ES 0, REVELA LOS 0 ADYACENTES Y LOS NUMEROS CON BOMBA ADYACENTE
def descubrir_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    # fila y columna son indices
    # requiere que la celda de tablero_visible este VACIA
    
    tablero: list[list[int]] = estado['tablero']

    celda_invisible = tablero[fila][columna]
    
    
    if celda_invisible == -1:
        estado["tablero_visible"][fila][columna] = BOMBA
        estado['juego_terminado'] = True

        # mostrar todas las bombas
        for fila_tablero in range(len(tablero)):
            for celda in range(len(estado["tablero"][0])):
                if tablero[fila_tablero][celda] == -1:
                    estado['tablero_visible'][fila_tablero][celda] = BOMBA

    if celda_invisible > 0:
        estado["tablero_visible"][fila][columna] = str(celda_invisible)
        
    if celda_invisible == 0:
        descubir_celdas_ceros(estado, (fila, columna), lista_ceros)
    
    if celda_invisible != -1 and todas_celdas_seguras_descubiertas(tablero, estado['tablero_visible']):
        estado['juego_terminado'] = True
    return

# EJERCICIO 7 ------------------------------------------------------------------------------------

def verificar_victoria(estado: EstadoJuego) -> bool:

    sumatoria: int = 0
    celdas_a_descubrir: int = (estado['filas'] * estado['columnas']) - estado["minas"]  # bien
    tablero_visible = estado['tablero_visible']
    for fila in range(len(tablero_visible)):
        for col in range(len(tablero_visible[0])):
            if estado['tablero'][fila][col] != -1 and tablero_visible[fila][col] != VACIO and tablero_visible[fila][col] != BOMBA:
                sumatoria += 1

    if celdas_a_descubrir == sumatoria:
        return True
    else: 
        return False

estado_test = {
        "filas": 3,
        "columnas":3,
        "minas": 2,
        "tablero": [
            [-1,1,0],
            [1,2, 1],
            [0,1,-1]
        ],
        "tablero_visible": [
            [VACIO, VACIO, VACIO],
            [VACIO, VACIO,VACIO],
            [VACIO, VACIO,VACIO],
        ],
        "juego_terminado": False
    }

# EJERCICIO 8 ------------------------------------------------------------------------------------

def reiniciar_juego(estado: EstadoJuego) -> None:

    tablero_nuevo: list[list[int]] = calcular_numeros(colocar_minas(estado['filas'], estado['columnas'], estado['minas']))
    
    # verifica que si el tablero es igual que el anterior que genere uno nuevo
    while estado['tablero'] == tablero_nuevo:
        tablero_nuevo = calcular_numeros(colocar_minas(estado['filas'], estado['columnas'], estado['minas']))

    estado['tablero'] = tablero_nuevo
    estado['juego_terminado'] = False
    estado['tablero_visible'] = crear_tablero_visible(estado['filas'], estado['columnas'])
    return

def eliminar_espacios (s: str) -> str:
    s_dos = ""
    for i in s:
        if i != ' ':
            s_dos= s_dos + i
    return s_dos

# EJERCICIO 9 ------------------------------------------------------------------------------------

def generar_linea_de_ceros(tablero: list[list[int]]):
    
    """
        Genera una linea de ceros separados por coma para comparar con la linea a guardar de guardar_estado(estado, ruta_directorio) y omitir la escritura de esa linea.
    """
    linea_de_ceros: str = ""

    for fila in range(len(tablero)):
        if fila == len(tablero) -1:
            linea_de_ceros = linea_de_ceros + str(0) 
        else: 
            linea_de_ceros = linea_de_ceros + str(0)+","
    return linea_de_ceros
    
def guardar_estado(estado: EstadoJuego, ruta_directorio: str) -> None:

    tablero = estado['tablero']
    tablero_visible = estado['tablero_visible']

    archivo_tablero = open(os.path.join(ruta_directorio, 'tablero.txt'), 'w')
    archivo_tablero_visible = open(os.path.join(ruta_directorio, 'tablero_visible.txt'), 'w')

    linea_de_ceros:str = generar_linea_de_ceros(tablero)

    # GENERA EL ARCHIVO TABLERO 
    for fila in range(len(tablero)):
        linea: str = ""
        for i in range(len(tablero[0])):
            if i == len(tablero[0])-1:
                linea= linea+str(tablero[fila][i])
            else:
                linea= linea+str(tablero[fila][i])+","
        linea = linea + "\n"
        if linea == linea_de_ceros + '\n':
            linea = ""
        else:
            archivo_tablero.writelines(linea)
        linea = ""
        
    # GENERA EL ARCHIVO TABLERO_VISIBLE
    for fila in range(len(tablero_visible)):
        linea_tablero_visible: str = ""
        for i in range(len(tablero_visible[0])):
            if i == len(tablero_visible[0])-1:
                if tablero_visible[fila][i] == BANDERA:
                    linea_tablero_visible= linea_tablero_visible+"*"
                elif tablero_visible[fila][i] == VACIO:
                    linea_tablero_visible= linea_tablero_visible+"?"
                else:
                    linea_tablero_visible= linea_tablero_visible+str(tablero_visible[fila][i])
            else:
                if tablero_visible[fila][i] == BANDERA:
                    linea_tablero_visible= linea_tablero_visible+"*"+","
                elif tablero_visible[fila][i] == VACIO:
                    linea_tablero_visible= linea_tablero_visible+"?"+","
                else:
                    linea_tablero_visible= linea_tablero_visible+str(tablero_visible[fila][i])+","
        linea_tablero_visible = linea_tablero_visible + "\n"
        archivo_tablero_visible.writelines(linea_tablero_visible)
        linea_tablero_visible = ""
    
    archivo_tablero.close()
    archivo_tablero_visible.close()

    return

guardar_estado(estado_test, './dir')

# EJERCICIO 10 ------------------------------------------------------------------------------------

def cargar_estado(estado: EstadoJuego, ruta_directorio: str) -> bool:
    return False