from bibgrafo.grafo_lista_adj_dir import GrafoListaAdjacenciaDirecionado
from bibgrafo.grafo_errors import *


class MeuGrafo(GrafoListaAdjacenciaDirecionado):

    def dfsCicle(self, verticeList, vertice):
        verticeList[vertice][0] = 1
        lista = verticeList[vertice]
        try:
            for i in range(1,len(lista)):
                if verticeList[lista[i]][0] == 1:
                    return True
                elif (self.dfsCicle(verticeList, lista[i])):
                    return True
        except:
            return False
        return False

    def isCicle(self):
        verticeList = {}
        for v in self.vertices:
            verticeList[v.rotulo] = [0]
        for a in self.arestas:
            verticeList[self.arestas[a].v1.rotulo].append(self.arestas[a].v2.rotulo)
        for v in verticeList:
            for vertice in verticeList:
                verticeList[vertice][0] = 0
            if self.dfsCicle(verticeList, v):
                return True
        return False
    def isTree(self):
        parents = {}
        for v in self.vertices:
            parents[v.rotulo] = [ [],[] ]
        for a in self.arestas:
            actualArest = self.arestas[a]
            parents[actualArest.v2.rotulo][0].append(actualArest.v1.rotulo)
            if (len(parents[actualArest.v2.rotulo][0]) > 1):
                return False
            parents[actualArest.v1.rotulo][1].append(actualArest.v2.rotulo)
        root = 0
        for v in parents:
            if(len(parents[v][0]) == 0):
                root+=1
        if(root != 1):
            return False
        return True
    def isBiparted(self):
        firstGroup = []
        secondGroup = []
        for a in self.arestas:
            v1 = self.arestas[a].v1.rotulo
            v2 = self.arestas[a].v2.rotulo
            if(v1 in firstGroup):
                if(v2 in firstGroup):
                    return False
                elif(not v2 in secondGroup):
                    secondGroup.append(v2)
            if(v1 in secondGroup):
                if(v2 in secondGroup):
                    return False
                elif(not v2 in firstGroup):
                    firstGroup.append(v2)
            else:
                if(v2 in firstGroup):
                    secondGroup.append(v1)
                elif(v2 in secondGroup):
                    firstGroup.append(v1)
                else:
                    firstGroup.append(v1)
                    secondGroup.append(v2)
        return True
    def lessPath(self, startVertice, finalVertice):
        if(startVertice != finalVertice):
            nextVertice = []
            weights = []
            for a in self.arestas:
                actualArest = self.arestas[a]
                if(actualArest.v1.rotulo == startVertice):
                    nextVertice.append(actualArest.v2.rotulo)
                    weights.append(actualArest.peso)
            if (nextVertice == []):
                return -1
            i = 0
            while(i < len(nextVertice)):
                newWeight = self.lessPath(nextVertice[i],finalVertice)
                if(newWeight == -1):
                    weights.pop(i)
                    nextVertice.pop(i)
                    continue
                else:
                    weights[i] = newWeight + weights[i]
                i+=1
            return min(weights)
        else:
            return 0