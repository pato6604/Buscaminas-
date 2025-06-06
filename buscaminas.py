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

def existe_archivo(ruta_directorio: str, nombre_archivo:str) -> bool:
    """Chequea si existe el archivo en la ruta dada"""
    return os.path.exists(os.path.join(ruta_directorio, nombre_archivo))

# EJERCICIO 1 ------------------------------------------------------------------------------------

def colocar_minas(filas:int, columnas: int, minas:int) -> list[list[int]]:
    """Genera un tablero (de longitud filas * columnas) donde estan repartidas las minas (-1) aleatoriamnete  """
    
    tablero:list[list[int]] = []

    # inicializa el tablero con todo 0
    def crear_tablero_de_ceros (filas:int, columnas: int) -> None:
        """Genera el tablero de longitud filas * columnas con todo 0 """
      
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
    """Verifica si la celda esta en el tablero  """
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
    """ Devuelve la cantidad de bombas adyacentes de una celda y lo reemplaza en la misma """
    def cant_bombas (tablero: list[list[int]], celda: tuple[int,int]) -> int: 
        """Devuelve la cantidad de bombas adyacentes a una celda  """
        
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
     #reemplaza en cada celda el numero de bombas adyacentes
    for fila in range(len(tablero)):
        for col in range(len(tablero)):
            if tablero[fila][col] != -1:
                tablero[fila][col] = cant_bombas(tablero, (fila, col))

    return tablero

def crear_tablero_visible (filas:int, columnas: int) -> list[list[str]]:
    """Crea el tablero visible (con la misma longitud que el tablero)   """
    tablero_visible: list[list[str]] = []

    for fila in range(filas):
        tablero_visible.append([])
        for col in range(columnas):
            tablero_visible[fila].append(VACIO)

    return tablero_visible

# EJERCICIO 3 ------------------------------------------------------------------------------------                
                
def crear_juego(filas:int, columnas:int, minas:int) -> EstadoJuego:
    """Crea el juego con todos los parametros dados """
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
    """Obtiene el estado del tablero visible  """
    return estado["tablero_visible"]

# EJERCICIO 5 ------------------------------------------------------------------------------------

def marcar_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """Marca la celda seleccionada con una bandera si no hay y la saca si hay """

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
    
def celdas_adyacentes (estado: EstadoJuego, celda:tuple[int,int], lista_ceros: list[tuple[int,int]]) -> None:
    """Revela la celda si es un numero y si es cero agrega la coordenada a una lista de parametro para que recorra esas coordenadas recursivamente  """
    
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
        # SI ES POSICION VALIDA, ES 0 Y NO ESTA REVELADA: SE GUARDA EN UNA LISTA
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
    """La recursion en cuestion para descubrir las celdas  """
    
    estado['tablero_visible'][celda[0]][celda[1]] = "0"
    
    celdas_adyacentes(estado, celda, lista_ceros) # mete las posiciones de los 0 adyacentes y descubre las celdas 
    for celda in lista_ceros:
        descubir_celdas_ceros(estado, celda, lista_ceros)
    return

def todas_celdas_seguras_descubiertas(tablero:list[list[int]], tablero_visible:list[list[int]]) -> bool:
    """Chequea si todas las celdas seguras esten descubiertas  """
    
    for x in range(len(tablero_visible)):
        for y in range(len(tablero_visible[0])):
            # si encuentro uno que no es bomba cubierto devuelvo false, sino significa que todos estan descubiertos (true) 
            if tablero[x][y] != -1 and (tablero_visible[x][y] == BANDERA or tablero_visible[x][y] == VACIO):
                return False
    return True       


def descubrir_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """Revela la celda seleccionada, termina el juego (si revelas todas las celdas seguras o si revelas una bomba, en el segundo caso revela todas las bombas)""" 
    
    tablero: list[list[int]] = estado['tablero']

    celda_invisible = tablero[fila][columna]
    
    if estado['juego_terminado'] == True:
        return
    # termina el juego por perder
    if celda_invisible == -1:
        estado["tablero_visible"][fila][columna] = BOMBA
        estado['juego_terminado'] = True

        # mostrar todas las bombas
        for fila_tablero in range(len(tablero)):
            for celda in range(len(estado["tablero"][0])):
                if tablero[fila_tablero][celda] == -1:
                    estado['tablero_visible'][fila_tablero][celda] = BOMBA

    # revela la celda                 
    if celda_invisible > 0:
        estado["tablero_visible"][fila][columna] = str(celda_invisible)
        
    if celda_invisible == 0:
        descubir_celdas_ceros(estado, (fila, columna), lista_ceros)
    # termina el juego por ganar
    if celda_invisible != -1 and todas_celdas_seguras_descubiertas(tablero, estado['tablero_visible']):
        estado['juego_terminado'] = True
    return

# EJERCICIO 7 ------------------------------------------------------------------------------------

def verificar_victoria(estado: EstadoJuego) -> bool:
    """Verifica si ganaste  """
    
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

# EJERCICIO 8 ------------------------------------------------------------------------------------

def reiniciar_juego(estado: EstadoJuego) -> None:
    """Reinicia el juego con un tablero distinto  """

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
    
    """Genera una linea de ceros separados por coma para comparar con la linea a guardar de guardar_estado(estado, ruta_directorio) y omitir la escritura de esa linea."""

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

# EJERCICIO 10 ------------------------------------------------------------------------------------

def filas_iguales (texto: list[str], filas: int) -> bool:
    # requiere no hay fila de 0s en tablero original
    return len(texto) == filas

def cantidad_comas (text: list[str]) -> int:
    cant_comas: int = 0
    for linea in text:
        for char in linea:
            if char == ',':
                cant_comas += 1
    return cant_comas

def cantidad_comas_correcta (text: list[str], columnas:int) -> bool:
    cant_comas: int = 0
    for linea in text:
        for char in linea:
            if char == ',':
                cant_comas += 1
        if cant_comas != columnas-1:
            return False
        cant_comas = 0
    return True

mock_estado: EstadoJuego = {
    'filas': 3, 
    'columnas': 3,
    'minas': 5, 
    'tablero': [
        [-1, -1, -1],
        [2, 5, -1],
        [0, 2, -1]
        ],
    'tablero_visible': [
        [VACIO, VACIO, VACIO], 
        ["2", "5", VACIO],
        [VACIO, BANDERA, VACIO]
        ],
    'juego_terminado': False
    }

def tablero_visible_a_matriz (texto: list[str]) -> list[list[str]]:
    """
    Crea una matriz en base al archivo tablero_visible.txt
    """
    matriz: list[list[int]] = []
    cant_filas:int = len(texto)
    char_permitidos: list[str] = ['?','0','1','2','3','4','5','6','7','8', "*"] 
    indice = 0
    
    # agrega filas
    for fila in range(cant_filas):
        matriz.append([])
    
    for linea in texto:
        for char in linea:
            if char in char_permitidos:   
                if char == "*":
                    matriz[indice].append(BANDERA)
                elif char == '?':
                    matriz[indice].append(VACIO)
                else:
                    matriz[indice].append(char)
        indice += 1
    return matriz
                
def tablero_a_matriz (texto: list[str]) -> list[list[int]]:
    """
    Crea una matriz en base al archivo tablero.txt verificando si los -1 como dos caracteres
    """
    matriz: list[list[int]] = []
    cant_filas:int = len(texto)
    char_permitidos: list[str] = ['-','0','1','2','3','4','5','6','7','8'] 
    # agrega filas
    for fila in range(cant_filas):
        matriz.append([])
    
    indice = 0

    for linea in texto:        
        for char_index in range(len(linea)):
            if linea[char_index] in char_permitidos:
                if linea[char_index] == '-' and linea[char_index+1] == "1":
                    matriz[indice].append(int(linea[char_index]+linea[char_index+1])) 
                elif linea[char_index-1] != '-':
                    matriz[indice].append(int(linea[char_index])) 
            else:
                if linea[char_index] != ',' and linea[char_index] != '\n':
                    matriz[indice].append(9)
                # los 9 son caracteres no validos, la siguiente funcion tiene_al_menos_una_bomba_y_numeros_correcto va a atrapar el error y devolver falso
        indice += 1
    return matriz

def matrices_iguales(m1: list[list[int]], m2: list[list[int]]) -> bool:
    dimension_m1 = len(m1)*len(m1[0])
    dimension_m2 = len(m2)*len(m2[0])

    if dimension_m1 != dimension_m2:
           return False
    for x in range(len(m1)):
        for y in range(len(m1[0])):        
            if m1[x][y] != m2[x][y]:
                return False
    return True

def tiene_al_menos_una_bomba_y_numeros_correcto (tablero:list[list]) -> bool:
    cant_bombas : int = 0

    tablero_archivo = []

    # COPIO LA MATRIZ
    for fila in range(len(tablero)):
        tablero_archivo.append([])
        for i in range(len(tablero[0])):
            tablero_archivo[fila].append(tablero[fila][i])

    for x in range(len(tablero)):
        for y in range(len(tablero[0])):
            if tablero[x][y] == -1:
                cant_bombas += 1
            else:
                tablero[x][y] = 0

    tablero_con_numeros = calcular_numeros(tablero)

    if matrices_iguales(tablero_archivo, tablero_con_numeros) and cant_bombas > 1:
        return True
    else:
        return False
    
def cargar_estado(estado: EstadoJuego, ruta_directorio: str) -> bool:

    if not existe_archivo(ruta_directorio, 'tablero.txt')  or not existe_archivo(ruta_directorio, 'tablero_visible.txt'):
        return False

    archivo_tablero = open(os.path.join(ruta_directorio, 'tablero.txt'))
    tablero_read_lines = archivo_tablero.readlines()

    archivo_tablero_visible = open(os.path.join(ruta_directorio, 'tablero_visible.txt'))
    tablero_visible_read_lines = archivo_tablero_visible.readlines()

    tablero_txt_a_matriz: list[list[int]] = tablero_a_matriz(tablero_read_lines)

    if not filas_iguales(tablero_visible_read_lines, estado['filas']) or not filas_iguales(tablero_read_lines, estado['filas']):
        archivo_tablero.close()
        archivo_tablero_visible.close()
        return False

    if not cantidad_comas_correcta(tablero_visible_read_lines, estado['filas']) or not cantidad_comas_correcta(tablero_read_lines, estado['filas']):
        archivo_tablero.close()
        archivo_tablero_visible.close()
        return False

    if not tiene_al_menos_una_bomba_y_numeros_correcto(tablero_txt_a_matriz):
        archivo_tablero.close()
        archivo_tablero_visible.close()
        return False

    cant_bombas_tablero:int = 0
    # calcula las bombas
    for fila in tablero_txt_a_matriz:
        for celda in fila:
            if celda == -1:
                cant_bombas_tablero += 1  

    estado['filas'] = len(tablero_read_lines)
    estado['columnas'] = cantidad_comas(tablero_read_lines[0]) + 1
    estado['minas'] = cant_bombas_tablero
    estado['juego_terminado'] = False
    estado['tablero'] = tablero_txt_a_matriz
    estado['tablero_visible'] = tablero_visible_a_matriz(tablero_visible_read_lines)

    archivo_tablero.close()
    archivo_tablero_visible.close()

    return True
