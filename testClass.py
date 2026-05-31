import unittest
from meu_grafo_lista_adj_dir import *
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
        self.grafo1.adiciona_aresta('a1','A','B')
        self.grafo1.adiciona_aresta('a2','B','C')
        self.grafo1.adiciona_aresta('a3','C','A')
        self.grafo2 = MeuGrafo()
        self.grafo2.adiciona_vertice('A')
        self.grafo2.adiciona_vertice('B')
        self.grafo2.adiciona_vertice('C')
        self.grafo2.adiciona_vertice('D')
        self.grafo2.adiciona_vertice('E')
        self.grafo2.adiciona_aresta('a1', 'A', 'B')
        self.grafo2.adiciona_aresta('a2', 'B', 'C')
        self.grafo2.adiciona_aresta('a3', 'C', 'D')
        self.grafo2.adiciona_aresta('a4', 'D', 'E')
        self.grafo2.adiciona_aresta('a5', 'E', 'D')
        #Tree Grafos
        self.grafo3 = MeuGrafo()
        self.grafo3.adiciona_vertice('A')
        self.grafo3.adiciona_vertice('B')
        self.grafo3.adiciona_vertice('C')
        self.grafo3.adiciona_vertice('D')
        self.grafo3.adiciona_aresta('a1', 'A', 'B')
        self.grafo3.adiciona_aresta('a2', 'A', 'C')
        self.grafo3.adiciona_aresta('a3', 'B', 'D')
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