from bibgrafo.grafo_matriz_adj_dir import *
from bibgrafo.grafo_errors import *

class MeuGrafoMatriz(GrafoMatrizAdjacenciaDirecionado):

    def warshallMatrix(self):
        result = []
        length = len(self.matriz)
        for i in range(length):
            list = []
            for j in range(length):
                if(self.matriz[i][j] == {} and i!=j):
                    list.append(0)
                else:
                    list.append(1)
            result.append(list)
        for i in range(length):
            for j in range(length):
                if(result[i][j] == 1 and i != j):
                    for k in range(length):
                        result[i][k] = max(result[i][k],result[j][k])
        return result