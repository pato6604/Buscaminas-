import unittest
from buscaminas import (crear_juego, descubrir_celda, marcar_celda, obtener_estado_tablero_visible,
                               reiniciar_juego, colocar_minas, calcular_numeros, verificar_victoria, guardar_estado, cargar_estado, BOMBA, BANDERA, VACIO, EstadoJuego)

def cant_minas_en_tablero(tablero: list[list[int]]) -> bool:
    """Chequea que el número de minas en el tablero sea igual al número de minas esperado"""
    contador_minas:int = 0
    for fila in tablero:
        for celda in fila:
            if celda == -1:
                contador_minas += 1
    return contador_minas

def dimension_correcta(tablero: list[list[int]], filas: int, columnas: int) -> bool:
    """Chequea que el tablero tenga las dimensiones correctas"""
    if len(tablero) != filas:
        return False
    for fila in tablero:
        if len(fila) != columnas:
            return False
    return True

# EJERCICIO 1 

class EjercicioUnoTestCase(unittest.TestCase):  
    def test_solo_unos_y_ceros (self):
        tablero = colocar_minas(10,10,20)
        for fila in tablero:
            for celda in fila:
                self.assertIn(celda, [0,-1])

    def test_cantidad_bombas_correcta (self):
        tablero: list[list[int]] = colocar_minas(10,10,20)
        cant_minas: int = 0
        for fila in tablero:
            for celda in fila:
                if celda == -1:
                    cant_minas += 1
        self.assertEqual(cant_minas, 20)

class EjercicioDosTestCase(unittest.TestCase):

    def test_cant_numeros_correcta_matriz_cuadrada (self):
        tablero:list[list[int]] = [
            [-1,0,0],
            [0,0,-1],
            [-1,0,0]
        ]
        calcular_numeros(tablero)
        tablero_con_numeros = [
            [-1, 2, 1],
            [2,3,-1],
            [-1,2,1],
        ]
        self.assertEqual(tablero, tablero_con_numeros)

    def test_cant_numeros_correcta_matriz_no_cuadrada (self):
        tablero:list[list[int]] = [
            [-1,0,0,0],
            [0,-1,0,0],
            [-1,0,0,0]
        ]
        calcular_numeros(tablero)
        tablero_con_numeros = [
            [-1, 2, 1, 0],
            [3,-1,1,0],
            [-1,2,1,0]
        ]
        self.assertEqual(tablero, tablero_con_numeros)


    def test_bombas_no_cambian(self):
        tablero:list[list[int]] = [
            [-1,0,0],
            [0,0,-1],
            [-1,0,0]
        ]
        posicion_bombas: list[tuple[int,int]] = [(0,0), (1,2), (2,0)]
        for coord in posicion_bombas:
            self.assertEqual(tablero[coord[0]][coord[1]], -1)
        self.assertNotEqual(tablero[1][1], -1)
        
    def test_no_cambia_dimension(self):
        tablero = [
            [-1,0,0],
            [0,0,-1],
            [-1,0,0]
        ]
        calcular_numeros(tablero)
        dimensiones_tablero = len(tablero) * len(tablero[0])
        self.assertEqual(dimensiones_tablero, 9)

class EjercicioTresTestCase(unittest.TestCase):
    def test_tablero_invalido(self):
        filas = 0
        columnas = 0
        minas = 0
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        # qué pasa con un tablero que no tiene nada? Testeo tanto en el talero-backend como el tablero_visible .
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))

    def test_tablero_1(self):
        filas = 3
        columnas = 3
        minas = 5
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        # Testeo tanto en el talero-backend como el tablero_visible que corresponda con sus dimensiones.
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))	
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
		# Testeo que el resto es lo esperado
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
                # Testeo que haya al menos una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)

    def test_tablero_sin_minas(self):
            filas = 3
            columnas = 3
            minas = 0
            estado: EstadoJuego = crear_juego(filas, columnas, minas)
            # Testeo tanto en el talero-backend como el tablero_visible que corresponda con sus dimensiones.
            self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
            self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))	
            # Testeo que el resto es lo esperado
            self.assertEqual(estado['filas'], filas)
            self.assertEqual(estado['columnas'], columnas)
            self.assertEqual(estado['minas'], minas)
            self.assertFalse(estado['juego_terminado'])
            # Testeo que haya al menos una mina en el tablero --> no tiene,
            self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)

    def test_tablero_lleno_de_minas(self):
            filas = 3
            columnas = 3
            minas = 9
            estado: EstadoJuego = crear_juego(filas, columnas, minas)
            # Testeo tanto en el talero-backend como el tablero_visible que corresponda con sus dimensiones.
            self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
            self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))	
            # Testeo que el resto es lo esperado
            self.assertEqual(estado['filas'], filas)
            self.assertEqual(estado['columnas'], columnas)
            self.assertEqual(estado['minas'], minas)
            self.assertFalse(estado['juego_terminado'])
                # Testeo que haya al menos una mina en el tablero --> tiene demás
            self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)

class EjercicioCincoTestCase(unittest.TestCase):
    def test_bandera_en_cero(self):
        estado: EstadoJuego = {
				'filas': 3,
                'columnas': 3,
				'minas': 5,
				'tablero': [
                         [-1,0-1],
                         [0,-1,0],
                         [-1,0-1]
                         ],

				'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO]],
				'juego_terminado': False
			    }
        marcar_celda(estado, 0, 2) #marcar_celda(estado, fila, columna)
        self.assertEqual(estado['tablero_visible'], [
                [VACIO, BANDERA, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ])
                #veo que el tablero no se haya modificado
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 5)
        self.assertEqual(estado['tablero']     ) #falta tablero backend
        self.assertFalse(estado['juego_terminado']) #debería dar falso ya que el juego no terminó, puse una bandera en un 0
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 5)

    def test_bandera_en_bomba(self):
        estado: EstadoJuego = {
				'filas': 3,
				'columnas': 3,
				'minas': 5,
				'tablero': [[-1,0-1], [0,-1,0],[-1,0-1]],
				'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO]],
				'juego_terminado': False
			}
	    
        marcar_celda(estado, 1,1 ) #marcar_celda(estado, fila, columna)
        self.assertEqual(estado['tablero_visible'], [[VACIO, VACIO, VACIO],[VACIO, BANDERA, VACIO],[VACIO, VACIO, VACIO]])
	    #veo que el tablero no se haya modificado
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 5)
        self.assertEqual(estado['tablero']     )#falta tablero backend
        self.assertFalse(estado['juego_terminado']) #debería dar falso ya que el juego no terminó, puse una bandera en un (-1) me faltan más bombas
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 5)

    def test_bandera_en_bomba(self):
        estado: EstadoJuego = {
				'filas': 3,
				'columnas': 3,
				'minas': 1,
				'tablero': [[0,0,0], [0,0,0],[0,0,1]],
				'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO]],
				'juego_terminado': False
			}
        marcar_celda(estado, 2,2 ) #marcar_celda(estado, fila, columna)
        self.assertEqual(estado['tablero_visible'], [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, BANDERA]])
			#veo que el tablero no se haya modificado
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero']    ) #falta tablero backend
        self.assertFalse(estado['juego_terminado']) #debería dar TRUE 
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)

if __name__ == '__main__':  # pragma: no cover
        unittest.main() # pragma: no cover