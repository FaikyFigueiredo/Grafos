import unittest
from meu_grafo_lista_adj_dir import *
from meu_grafo_matriz_adj_dir import *
from bibgrafo.aresta import Aresta
from bibgrafo.vertice import Vertice
from bibgrafo.grafo_errors import *
from bibgrafo.grafo_json import GrafoJSON
from bibgrafo.grafo_builder import GrafoBuilder

class TestGrafo(unittest.TestCase):
    def setUp(self):
        #Cicle Grafos
        self.grafo1 = MeuGrafo()
        self.grafo1.adiciona_vertice('A')
        self.grafo1.adiciona_vertice('B')
        self.grafo1.adiciona_vertice('C')
        self.grafo1.adiciona_aresta('a1','A','B',1)
        self.grafo1.adiciona_aresta('a2','B','C',2)
        self.grafo1.adiciona_aresta('a3','C','A',3)
        self.grafo2 = MeuGrafo()
        self.grafo2.adiciona_vertice('A')
        self.grafo2.adiciona_vertice('B')
        self.grafo2.adiciona_vertice('C')
        self.grafo2.adiciona_vertice('D')
        self.grafo2.adiciona_vertice('E')
        self.grafo2.adiciona_aresta('a1', 'A', 'B',4)
        self.grafo2.adiciona_aresta('a2', 'B', 'C',5)
        self.grafo2.adiciona_aresta('a3', 'C', 'D',6)
        self.grafo2.adiciona_aresta('a4', 'D', 'E',7)
        self.grafo2.adiciona_aresta('a5', 'E', 'D',8)
        #Tree Grafos
        self.grafo3 = MeuGrafo()
        self.grafo3.adiciona_vertice('A')
        self.grafo3.adiciona_vertice('B')
        self.grafo3.adiciona_vertice('C')
        self.grafo3.adiciona_vertice('D')
        self.grafo3.adiciona_aresta('a1', 'A', 'B',9)
        self.grafo3.adiciona_aresta('a2', 'A', 'C',10)
        self.grafo3.adiciona_aresta('a3', 'B', 'D',11)

        #Same Grafos, but matrix

        self.grafoMatriz1 = MeuGrafoMatriz()
        self.grafoMatriz1.adiciona_vertice('A')
        self.grafoMatriz1.adiciona_vertice('B')
        self.grafoMatriz1.adiciona_vertice('C')
        self.grafoMatriz1.adiciona_aresta('a1','A','B')
        self.grafoMatriz1.adiciona_aresta('a2','B','C')
        self.grafoMatriz1.adiciona_aresta('a3','C','A')

        #Warshall Matrix of Grafo1:
        self.warshall1 = [
            [1,1,1],
            [1,1,1],
            [1,1,1]
        ]

        self.grafoMatriz2 = MeuGrafoMatriz()
        self.grafoMatriz2.adiciona_vertice('A')
        self.grafoMatriz2.adiciona_vertice('B')
        self.grafoMatriz2.adiciona_vertice('C')
        self.grafoMatriz2.adiciona_vertice('D')
        self.grafoMatriz2.adiciona_vertice('E')
        self.grafoMatriz2.adiciona_aresta('a1', 'A', 'B')
        self.grafoMatriz2.adiciona_aresta('a2', 'B', 'C')
        self.grafoMatriz2.adiciona_aresta('a3', 'C', 'D')
        self.grafoMatriz2.adiciona_aresta('a4', 'D', 'E')
        self.grafoMatriz2.adiciona_aresta('a5', 'E', 'D')
        
        #Warshall Matrix of Grafo Two:
        self.warshall2 =[
            [1,1,1,1,1],
            [0,1,1,1,1],
            [0,0,1,1,1],
            [0,0,0,1,1],
            [0,0,0,1,1]
        ]
        
        #Tree Grafos
        self.grafoMatriz3 = MeuGrafoMatriz()
        self.grafoMatriz3.adiciona_vertice('A')
        self.grafoMatriz3.adiciona_vertice('B')
        self.grafoMatriz3.adiciona_vertice('C')
        self.grafoMatriz3.adiciona_vertice('D')
        self.grafoMatriz3.adiciona_aresta('a1', 'A', 'B')
        self.grafoMatriz3.adiciona_aresta('a2', 'A', 'C')
        self.grafoMatriz3.adiciona_aresta('a3', 'B', 'D')
    
        #Warshall Matrix of Grafo Two:
        self.warshall3 =[
            [1,1,1,1],
            [0,1,0,1],
            [0,0,1,0],
            [0,0,0,1],
        ]
    
    def testCicle(self):
        self.assertTrue(self.grafo1.isCicle())
        self.assertTrue(self.grafo2.isCicle())
        self.assertFalse(self.grafo3.isCicle())
    def testTree(self):
        self.assertFalse(self.grafo1.isTree())
        self.assertFalse(self.grafo2.isTree())
        self.assertTrue(self.grafo3.isTree())
    def testBiparted(self):
        self.assertFalse(self.grafo1.isBiparted())
        self.assertTrue(self.grafo2.isBiparted())
        self.assertTrue(self.grafo3.isBiparted())
    def testWarshall(self):
        self.assertEqual(self.grafoMatriz1.warshallMatrix(),self.warshall1)
        self.assertEqual(self.grafoMatriz2.warshallMatrix(), self.warshall2)
        self.assertEqual(self.grafoMatriz3.warshallMatrix(), self.warshall3)
    def testDijkstra(self):
        self.assertEqual(self.grafo1.lessPath('A','C'),3)
        self.assertEqual(self.grafo2.lessPath('A','E'),22)
        self.assertEqual(self.grafo3.lessPath('A','D'),20)