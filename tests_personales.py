import unittest
import os
from buscaminas import (cantidad_comas, matrices_iguales, tablero_visible_a_matriz, es_pos_valida, celdas_adyacentes, descubir_celdas_ceros, tablero_a_matriz, tablero_visible_a_matriz, crear_juego, descubrir_celda, marcar_celda, obtener_estado_tablero_visible,
                               reiniciar_juego, colocar_minas, calcular_numeros, verificar_victoria, guardar_estado, cargar_estado, BOMBA, BANDERA, VACIO, EstadoJuego)

# Mocks y constantes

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
        ["2", BANDERA, VACIO],
        [VACIO, VACIO, VACIO]
        ],
    'juego_terminado': False
    }

tablero_original =  [
        [-1, -1, -1],
        [2, 5, -1],
        [0, 2, -1]
    ]

tablero_visible_original: list[list[str]] = [
    [VACIO, VACIO, VACIO], 
    ["2", "5", VACIO],
    [VACIO, VACIO, VACIO]
]

# AUXILIARES PARA TESTING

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

class EjercicioOchoTestCase(unittest.TestCase):
    def test_reiniciar_juego (self):
        reiniciar_juego(mock_estado)
        self.assertNotEqual(tablero_original, mock_estado['tablero'])
        self.assertFalse(mock_estado['juego_terminado'])
        self.assertEqual(mock_estado['tablero_visible'], [[VACIO,VACIO,VACIO],[VACIO,VACIO,VACIO],[VACIO,VACIO,VACIO],])

        mock_estado['juego_terminado'] = False
        mock_estado['tablero'] = tablero_original
        mock_estado['tablero_visible'] = tablero_visible_original
        

class EjercicioCincoTestCase(unittest.TestCase):

    def test_juego_terminado_no_cambia_nada(self):
        estado: EstadoJuego = {
                'filas': 3,
                'columnas': 3,
                'minas': 5,
                'tablero': [
                         [-1,0-1],
                         [0,-1,0],
                         [-1,0-1]
                         ],
                'tablero_visible': [
                    [VACIO, VACIO, VACIO],
                    [VACIO, BANDERA, VACIO],
                    [VACIO, VACIO, VACIO]
                ],
                'juego_terminado': True
                }
        marcar_celda(estado, 1, 1)
        self.assertEqual(estado["tablero_visible"], [[VACIO,VACIO,VACIO],[VACIO,BANDERA,VACIO],[VACIO,VACIO,VACIO]])

    def test_desmarcar_bandera(self):
        estado: EstadoJuego = {
                'filas': 3,
                'columnas': 3,
                'minas': 5,
                'tablero': [
                         [-1,0-1],
                         [0,-1,0],
                         [-1,0-1]
                         ],
                'tablero_visible': [
                    [VACIO, VACIO, VACIO],
                    [VACIO, BANDERA, VACIO],
                    [VACIO, VACIO, VACIO]
                ],
                'juego_terminado': False
                }
        marcar_celda(estado, 1, 1)
        self.assertEqual(estado["tablero_visible"], [[VACIO,VACIO,VACIO],[VACIO,VACIO,VACIO],[VACIO,VACIO,VACIO]])

    def test_marcar_bandera_en_bomba(self):
        estado: EstadoJuego = {
				'filas': 3,
                'columnas': 3,
				'minas': 5,
				'tablero': [
                         [-1,0-1],
                         [0,-1,0],
                         [-1,0-1]
                         ],
				'tablero_visible': [
                    [VACIO, VACIO, VACIO],
                    [VACIO, VACIO, VACIO],
                    [VACIO, VACIO, VACIO]
                ],
				'juego_terminado': False
			    }
        marcar_celda(estado, 0, 2) #marcar_celda(estado, fila, columna)
        self.assertEqual(estado['tablero_visible'], [
                [VACIO, VACIO, BANDERA],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ])
                #veo que el tablero no se haya modificado
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 5)
        # self.assertEqual(estado['tablero']) #falta tablero backend
        self.assertFalse(estado['juego_terminado']) #debería dar falso ya que el juego no terminó, puse una bandera en un 0
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 5)

    def test_bandera_en_bomba_distinto_de_bomba(self):
        estado: EstadoJuego = {
				'filas': 3,
				'columnas': 3,
				'minas': 5,
				'tablero': [[-1,0-1], [0,-1,0],[-1,0-1]],
				'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO]],
				'juego_terminado': False
			}
            
        marcar_celda(estado, 0,1 )
        self.assertEqual(estado['tablero_visible'], [[VACIO, BANDERA, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO]])
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 5)
        self.assertEqual(estado['tablero'], [[-1,0-1], [0,-1,0],[-1,0-1]])
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 5)

class EjercicioSeisTestCase(unittest.TestCase):
    # requiere que la celda de tablero visible sea VACIO, o sea no descubierta
    
    def test_juego_terminado_no_cambia_celda (self):
        mock_estado['juego_terminado'] = True
        descubrir_celda(mock_estado, 2, 0)
        self.assertEqual(mock_estado['tablero_visible'][2][0], VACIO)
        mock_estado['juego_terminado'] = False

    def test_si_es_bomba_termina_juego_y_muestra_bombas (self):
            
        tablero_visible_esperado: list[list[str]] = [
            [BOMBA,BOMBA,BOMBA],
            ['2','5',BOMBA], 
            [VACIO,VACIO,BOMBA]
            ]
        descubrir_celda(mock_estado, 0, 0)
        self.assertTrue(mock_estado['juego_terminado'])
        self.assertEqual(mock_estado['tablero_visible'], tablero_visible_esperado)
        
        # COMO DESCUBRIR_CELDA MODIFICA A ESTADO, VUELVO A LOS CAMBIOS ORIGINALES
        mock_estado['tablero_visible'] = tablero_visible_original
        mock_estado['juego_terminado'] = False
        
    def test_no_es_bomba_y_todas_celdas_descubiertas_juego_terminado_sino_descubre_celda (self):

        mock_estado['tablero_visible'] = [
            [VACIO,VACIO,VACIO],
            ['2','5', VACIO],
            [0,VACIO,VACIO]
        ]
        
        descubrir_celda(mock_estado, 2,1)
        
        self.assertTrue(mock_estado['juego_terminado'])

        mock_estado['juego_terminado'] = False

        mock_estado['tablero_visible'] = [
            [VACIO,VACIO,VACIO],
            ['2',VACIO, VACIO],
            [VACIO,VACIO,VACIO]
        ]

        descubrir_celda(mock_estado, 1,1)

        tablero_visible_esperado: list[list[str]] = [
            [VACIO,VACIO,VACIO],
            ["2","5",VACIO],
            [VACIO,VACIO,VACIO],
        ]

        self.assertEqual(mock_estado['tablero_visible'], tablero_visible_esperado)

        mock_estado['juego_terminado'] = False
        mock_estado['tablero_visible'] = tablero_visible_original

    def test_celda_es_cero_descubre_adyacentes_correctamente (self):
        mock_estado['tablero_visible'] = [
            [VACIO, VACIO, VACIO],
            [VACIO, VACIO, VACIO],
            [VACIO, VACIO, VACIO]
        ]

        descubrir_celda(mock_estado, 2,0)

        tablero_visible_esperado:list[list[int]] = [
            [VACIO,VACIO,VACIO],
            ["2","5",VACIO],
            ["0","2",VACIO]
        ]
        self.assertEqual(mock_estado['tablero_visible'], tablero_visible_esperado)
        mock_estado['tablero_visible'] = tablero_visible_original
        mock_estado['juego_terminado'] = False
        
    def test_celda_es_cero_descubre_adyacentes_correctamente_con_recursion (self):

        mock_estado['tablero'] = [
            [0,0,0,0,0],
            [1 ,2, 1,1,0],
            [-1,1,-1,1,0],
        ]

        mock_estado['tablero_visible'] = [
            [VACIO, VACIO, VACIO, VACIO,VACIO],
            [VACIO, VACIO, VACIO, VACIO,VACIO],
            [VACIO, VACIO, VACIO, VACIO,VACIO],
        ]

        descubrir_celda(mock_estado, 0,0)

        tablero_visible_esperado:list[list[int]] = [
            ["0","0","0","0","0",],
            ["1","2","1","1","0",],
            [VACIO,VACIO,VACIO,"1","0",],
        ]
        self.assertEqual(mock_estado['tablero_visible'], tablero_visible_esperado)
        mock_estado['tablero_visible'] = tablero_visible_original
        mock_estado['tablero'] = tablero_original
        mock_estado['juego_terminado'] = False

class EjercicioSieteTestCase(unittest.TestCase):

    def test_tablero_victorioso (self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 5,
            'tablero': [
                [-1, 0, -1],
                [0, -1, 0],
                [-1, 0, -1]
            ],
            'tablero_visible': [
                [VACIO, "4", VACIO],
                ["4", VACIO, "4"],
                [VACIO, "4", VACIO]
            ],
            'juego_terminado': False
            }
        self.assertTrue(verificar_victoria(estado)) 
        #testeo que lo demás no se haya modificado
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'],5)
        self.assertEqual(estado['tablero'], [
                [-1, 0, -1],
                [0, -1, 0],
                [-1, 0, -1]
            ])
        self.assertEqual(estado['tablero_visible'],[
                [VACIO, "4", VACIO],
                ["4", VACIO, "4"],
                [VACIO, "4", VACIO]
            ])
        self.assertFalse(estado['juego_terminado'])

    def test_tablero_perdedor(self):
            estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 5,
            'tablero': [
                [-1, 0, -1],
                [0, -1, 0],
                [-1, 0, -1]
            ],
            'tablero_visible': [
                [VACIO, "4", VACIO],
                [VACIO, VACIO, "4"],
                [VACIO, "4", VACIO]
            ],
            'juego_terminado': False
            }
            self.assertFalse(verificar_victoria(estado))
            #testeo que lo demás no se haya modificado
            self.assertEqual(estado['filas'], 3)
            self.assertEqual(estado['columnas'], 3)
            self.assertEqual(estado['minas'],5)
            self.assertEqual(estado['tablero'], [
                    [-1, 0, -1],
                    [0, -1, 0],
                    [-1, 0, -1]
                ])
            self.assertEqual(estado['tablero_visible'],[
                    [VACIO, "4", VACIO],
                    [VACIO, VACIO, "4"],
                    [VACIO, "4", VACIO]
                ])
            self.assertFalse(estado['juego_terminado'])

class EjercicioCuatroTestCase(unittest.TestCase):
    def test_estado_tablero_3x3(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 5,
            'tablero': [
                [-1, 0, -1],
                [0, -1, 0],
                [-1, 0, -1]
            ],
            'tablero_visible': [
                [VACIO, "4", VACIO],
                ["4", VACIO, "4"],
                [VACIO, "4", VACIO]
            ],
            'juego_terminado': False
            }
        self.assertEqual(obtener_estado_tablero_visible(estado),[
                [VACIO, "4", VACIO],
                ["4", VACIO, "4"],
                [VACIO, "4", VACIO]
            ])
        #veo que nada se haya modificado
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'],5)
        self.assertEqual(estado['tablero'], [
                [-1, 0, -1],
                [0, -1, 0],
                [-1, 0, -1]
            ])
        self.assertEqual(estado['tablero_visible'],[
                [VACIO, "4", VACIO],
                ["4", VACIO, "4"],
                [VACIO, "4", VACIO]
            ])
        self.assertFalse(estado['juego_terminado'])
    
class EjercicioNueveTestCase(unittest.TestCase):

    def test_tableros_guardados_correctamente (self):

        mock_estado['tablero_visible'] = [
            [VACIO, VACIO, VACIO], 
            ["2", "5", VACIO],
            [VACIO, BANDERA, VACIO]
        ]

        guardar_estado(mock_estado, './')

        tablero_archivo = open(os.path.join('./', 'tablero.txt'))
        tablero_visible_archivo = open(os.path.join('./', 'tablero_visible.txt'))
        tablero_read_lines = tablero_archivo.readlines()
        tablero_visible_read_lines = tablero_visible_archivo.readlines()

        tablero_read_lines_mock: list[str] = [
            "-1,-1,-1\n",
            "2,5,-1\n",
            "0,2,-1\n",
        ]
        
        tablero_visible_read_lines_mock: list[str] = [
            "?,?,?\n",
            "2,5,?\n",
            "?,*,?\n",
        ]
        
        self.assertEqual(tablero_read_lines, tablero_read_lines_mock)
        self.assertEqual(tablero_visible_read_lines, tablero_visible_read_lines_mock)

        mock_estado['tablero_visible'] = tablero_visible_original

        tablero_visible_archivo.close()
        tablero_archivo.close()

    def test_filas_y_columnas_correcta (self):

        guardar_estado(mock_estado, './')

        tablero_archivo = open(os.path.join('./', 'tablero.txt'))
        tablero_visible_archivo = open(os.path.join('./', 'tablero_visible.txt'))
        tablero_read_lines = tablero_archivo.readlines()
        tablero_visible_read_lines = tablero_visible_archivo.readlines()
        
        self.assertEqual(mock_estado['filas'], len(tablero_read_lines))
        self.assertEqual(mock_estado['filas'], len(tablero_visible_read_lines))

        for linea in tablero_read_lines:
            self.assertEqual(cantidad_comas(linea), mock_estado['columnas']-1)

        for linea in tablero_visible_read_lines:
            self.assertEqual(cantidad_comas(linea), mock_estado['columnas']-1)

        tablero_visible_archivo.close()
        tablero_archivo.close()
        
    def test_numeros_y_posiciones_correcta (self):

        guardar_estado(mock_estado, './')

        tablero_archivo = open(os.path.join('./', 'tablero.txt'))
        tablero_visible_archivo = open(os.path.join('./', 'tablero_visible.txt'))
        tablero_read_lines = tablero_archivo.readlines()
        tablero_visible_read_lines = tablero_visible_archivo.readlines()

        tablero_matriz: list[list[int]] = tablero_a_matriz(tablero_read_lines)
        tablero_visible_matriz: list[list[str]] = tablero_visible_a_matriz(tablero_visible_read_lines)
        
        self.assertEqual(tablero_visible_matriz, mock_estado['tablero_visible'])
        self.assertEqual(tablero_matriz, mock_estado['tablero'])

        tablero_visible_archivo.close()
        tablero_archivo.close()

class EjercicioDiezTestCase(unittest.TestCase):

    def test_no_existen_archivos (self):
        res: bool = cargar_estado(mock_estado, './directorio_vacio')
        self.assertFalse(res)

    # Casos donde existen los archivos:    
    def test_filas_no_iguales(self):
        # escribir archivos incorrecto
        mock_estado['tablero'] = [
            [1,1,1],
            [1,1,1],
            [1,1,1],
            [1,1,1],
        ]
        
        guardar_estado(mock_estado, './')
        mock_estado['tablero'] = [
            [1,1,1],
            [1,1,1],
            [1,1,1],
        ]
        res = cargar_estado(mock_estado, './')
        self.assertFalse(res)
        mock_estado['tablero'] = tablero_original

    def test_misma_cant_comas(self):
        # escribir archivos incorrecto
        mock_estado['tablero'] = [
            [1,1,1,1],
            [1,1,1,1],
            [1,1,1,1],
        ]
        guardar_estado(mock_estado, './')
        mock_estado['tablero'] = [
            [1,1,1],
            [1,1,1],
            [1,1,1],
        ]
        res = cargar_estado(mock_estado, './')
        self.assertFalse(res)
        mock_estado['tablero'] = tablero_original
        
    def test_tablero_numeros_correctos(self):
        # escribir archivos incorrecto
        mock_estado['tablero'] = [
            [-1, -1, -1],
            [2, 5, -1],
            [0, 3, -1]
        ]
        guardar_estado(mock_estado, './')
        [
            [-1, -1, -1],
            [2, 5, -1],
            [0, 2, -1]
        ]
        res = cargar_estado(mock_estado, './')
        self.assertFalse(res)
        mock_estado['tablero'] = tablero_original
        
    def test_ambos_archivos_correctos(self):
        # escribir archivos incorrecto
        guardar_estado(mock_estado, './')
        res = cargar_estado(mock_estado, './')
        self.assertTrue(res)

class funciones_auxiliaresTest (unittest.TestCase):
    def test_dimension_correcta(self):
        tablero_1: list[list[int]] = [
            [0,0,0],
            [0,0,0],
            [0,0,0],
        ]
        tablero_2: list[list[int]] = [
            [0,0,0],
            [0,0,0],
            [0,0,0],
            [0,0,0],
        ]
        self.assertTrue(dimension_correcta(tablero_1, 3,3))
        self.assertTrue(dimension_correcta(tablero_2, 4,3))
        self.assertFalse(dimension_correcta(tablero_1, 4,3))
        self.assertFalse(dimension_correcta(tablero_1, 3,4))

    def test_es_pos_valida (self):
        tablero: list[list[int]] = [
            [0,0,0],
            [0,0,0],
            [0,0,0]
        ]
        self.assertTrue(es_pos_valida(tablero, (0,0)))
        self.assertTrue(es_pos_valida(tablero, (2,2)))
        self.assertFalse(es_pos_valida(tablero, (-1,0)))
        self.assertFalse(es_pos_valida(tablero, (0,-1)))
        self.assertFalse(es_pos_valida(tablero, (3,0)))
        self.assertFalse(es_pos_valida(tablero, (0,3)))
        
    def test_matrices_iguales (self):
        m1 = [[1,1],[1,2]]
        m2 = [[1,1],[1,2]]
        m3 = [[1,1],[1,2],[1,3]]
        self.assertTrue(matrices_iguales(m1,m2))
        self.assertFalse(matrices_iguales(m1,m3))

    def test_tablero_a_matriz (self):
        """
            Esta funcion le pone un 9 a los caracteres invalidos para que la siguiente funcion se los saqu
        """
        texto_uno:list[str] = [
            '-1,1,0\n',
            '1,1,0\n',
            '0,0,0\n',
        ]
        texto_dos:list[str] = [
            '-1,1,0\n',
            '1,1,0\n',
            '0,0,b\n',
        ]
        res_uno = tablero_a_matriz(texto_uno)
        res_dos = tablero_a_matriz(texto_dos)

        self.assertEqual(res_uno, [[-1,1,0],[1,1,0],[0,0,0]])
        self.assertEqual(res_dos, [[-1,1,0],[1,1,0],[0,0,9]])

    def test_tablero_visible_a_matriz (self):
        texto:list[str] = [
            '?,?,?\n',
            '2,5,0\n',
            '?,*,?\n',
        ]
        res = tablero_visible_a_matriz(texto)

        self.assertEqual(res, [[VACIO,VACIO,VACIO],["2","5","0"], [VACIO,BANDERA,VACIO]])
        

if __name__ == '__main__':  # pragma: no cover
        unittest.main() # pragma: no cover