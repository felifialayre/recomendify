from tda_grafo import Grafo
from biblioteca_grafos import *
import heapq

class Recomendify:
    def __init__(self,archivo_datos):
        self._grafos={
            "usuarios_canciones":None,
            "canciones":None
        }
        self._componentes={
            "usuarios":set(),
            "canciones":set()
        }
        self._rankings= None
        self._datos=[]
        archivo = open(archivo_datos)
        for linea in archivo:
            linea = linea.split('\t')
            self._datos.append(linea)

    def _construir_grafo_usuarios_canciones(self):
        grafo_usuarios_canciones=Grafo(es_dirigido=False)
        for _, usuario, cancion, artista, _, playlist, _ in self._datos:
            vertice_cancion = f"{cancion} - {artista}"
            grafo_usuarios_canciones.agregar_vertice(str(usuario))
            grafo_usuarios_canciones.agregar_vertice(vertice_cancion)
            self._componentes["usuarios"].add(str(usuario))
            self._componentes["canciones"].add(vertice_cancion)
            grafo_usuarios_canciones.agregar_arista(str(usuario),vertice_cancion,peso=str(playlist))
        self._grafos["usuarios_canciones"] = grafo_usuarios_canciones

    def _construir_grafo_canciones(self):
        grafo_canciones=Grafo(es_dirigido=False)
        for _,_,cancion,artista,_,_,_, in self._datos:
            grafo_canciones.agregar_vertice(f"{cancion} - {artista}")
        for _, id_usuario_1, cancion_1, artista_1, _, _, _ in self._datos:
            for _, id_usuario_2, cancion_2, artista_2, _, _, _ in self._datos:
                if id_usuario_1 == id_usuario_2 and cancion_1 != cancion_2:
                    vertice_1 =f"{cancion_1} - {artista_1}"
                    vertice_2 =f"{cancion_2} - {artista_2}"
                    grafo_canciones.agregar_arista(vertice_1,vertice_2)
        self._grafos["canciones"] = grafo_canciones
 
    def hallar_camino(self, entrada):
        if self._grafos["usuarios_canciones"] is None:
            self._construir_grafo_usuarios_canciones()
        grafo = self._grafos["usuarios_canciones"]
        parametros = entrada.split('>>>>')
        if len(parametros) != 2:
            raise AttributeError("Parámetros Inválidos")
        origen=parametros[0].strip()
        destino=parametros[1].strip()
        if origen not in self._componentes["canciones"] or destino not in self._componentes["canciones"]:
            raise ValueError("Tanto el origen como el destino deben ser canciones")
        camino = bfs_camino_minimo(grafo,origen,destino)
        camino_completo=self._completar_camino(camino)
        return camino_completo

    def _completar_camino(self,camino):
        resultado=[]
        for i in range(0,len(camino)-1):
            actual=camino[i]
            siguiene=camino[i+1]
            resultado.append(actual)
            resultado.append(self._grafos["usuarios_canciones"].peso_arista(actual, siguiene))
        if len(camino) > 0:
            resultado.append(camino[-1])
        return resultado
    
    def hallar_mas_importantes(self, entrada):
        if len(entrada) < 1:
            raise AttributeError("Parámetros inválidos")
        if self._grafos["usuarios_canciones"] is None:
            self._construir_grafo_usuarios_canciones()
        grafo = self._grafos["usuarios_canciones"]
        if self._rankings is None:
            self._rankings = self._formatear_ranking_general(pagerank(grafo),"canciones")
        n=int(entrada)
        lista_rankings=self._rankings
        top_k= heapq.nlargest(n,lista_rankings)
        top_k= self._formatear_top_k(top_k)
        return top_k

    def _formatear_ranking_general(self, ranking, criterio):
        ranking_tuplas = []
        for v in ranking.keys():
            if v in self._componentes[criterio]:
                ranking_tuplas.append((ranking[v],v))
        return ranking_tuplas
    
    def _formatear_top_k(self,top_k):
        mas_importantes=[]
        for elemento in top_k:
            mas_importantes.append(elemento[1])
        return mas_importantes
    
    def hallar_recomendacion(self, entrada):
        if self._grafos["usuarios_canciones"] is None:
            self._construir_grafo_usuarios_canciones()
        grafo = self._grafos["usuarios_canciones"]
        partes = entrada.split()
        criterio=partes[0]
        n=int(partes[1])
        canciones=" ".join(partes[2:])
        canciones=canciones.split('>>>>')
        for i in range(0,len(canciones)):
            canciones[i] = canciones[i].strip()
            if canciones[i] not in self._componentes["canciones"]:
                raise AttributeError("Ingreso de canciones inválido")
        rankings=self._formatear_ranking_general(pagerank_personalizado(grafo,canciones),criterio)
        top_k= heapq.nlargest(n,rankings)
        top_k= self._formatear_top_k(top_k)
        return top_k
    
    def hallar_ciclo(self,entrada):
        if len(entrada) < 2:
            raise AttributeError("Parámetros inválidos")
        if self._grafos["canciones"] is None:
            self._construir_grafo_canciones()
        grafo = self._grafos["canciones"]
        partes = entrada.split()
        cant = partes[0]
        n = int(cant)  
        cancion_artista = " ".join(partes[1:])
        if cancion_artista not in grafo.obtener_vertices():
            return
        ciclo = dfs_ciclo(grafo, cancion_artista, n)
        return ciclo

    def hallar_rango(self, entrada):
        if len(entrada) < 2:
            raise AttributeError("Parámetros inválidos")
        if self._grafos["canciones"] is None:
            self._construir_grafo_canciones()
        grafo = self._grafos["canciones"]
        partes = entrada.split()
        cant = partes[0]
        n = int(cant)  
        cancion_artista = " ".join(partes[1:])
        if cancion_artista not in grafo.obtener_vertices():
            #error?
            return
        cantidad = bfs_rango(grafo, cancion_artista, n)
        return cantidad
        
