import unittest
from buscaminas import colocar_minas, calcular_numeros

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
    

if __name__ == '__main__':  # pragma: no cover
        unittest.main() # pragma: no cover