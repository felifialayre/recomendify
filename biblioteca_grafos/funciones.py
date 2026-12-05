import random
from collections import deque

from tda_grafo import Grafo


def bfs_camino_minimo(grafo: Grafo,origen,destino):
    padres = {origen: None}
    visitados = {origen}
    cola = deque([origen])
    
    while cola:
        v = cola.popleft()
        if v == destino:
            return devolver_camino(padres,origen,destino)
            
        for w in grafo.adyacentes(v):
            if w not in visitados:
                padres[w]=v
                visitados.add(w)           
                cola.append(w)
    return []

def devolver_camino(padres,origen,destino):
    camino = []
    v=destino
    while v!=origen:
        camino.append(v)
        v=padres[v]
    camino.append(origen)
    camino.reverse()
    return camino

def dfs_ciclo(grafo: Grafo,origen,n):
    visitados={}
    distancias={origen:0}
    padres={origen:None}
    return _dfs_ciclo(grafo,origen,visitados,padres,origen,distancias,n)


def _dfs_ciclo(grafo: Grafo, v, visitados, padres,origen,distancias,n):
    visitados[v] = True
    for w in grafo.adyacentes(v):
        if w == origen and distancias[v]==n-1 and w != padres[v]:
                return reconstruir_ciclo(padres, origen, v)
        elif w not in visitados and distancias[v]<n-1:
            padres[w] = v
            distancias[w]=distancias[v]+1
            ciclo = _dfs_ciclo(grafo, w, visitados, padres,origen,distancias,n)
            if ciclo is not None:
                return ciclo
    del visitados[v]
    return None

def reconstruir_ciclo(padre, inicio, fin):
    v = fin
    camino = []
    while v != inicio:
        camino.append(v)
        v = padre[v]
    camino.append(inicio)
    camino.reverse()  
    return camino

def bfs_rango(grafo: Grafo,origen,n):
    suma = 0
    padres = {origen: None}
    distancias={origen:0}
    visitados = {origen}
    cola = deque([origen])
    
    while cola:
        v = cola.popleft()
        if distancias[v]==n:
            suma += 1  
        elif distancias[v]>n:
            return suma
        for w in grafo.adyacentes(v):
            if w not in visitados:
                distancias[w]=distancias[v]+1
                if distancias[w]<=n:
                    padres[w]=v
                    visitados.add(w)           
                    cola.append(w)
    return suma

def pagerank(grafo: Grafo):
    #cantidad suficientes de iteraciones para que converja 
    iteraciones=52
    #factor de amortiguación
    d=0.85

    vertices=grafo.obtener_vertices()
    n=len(vertices)
    pagerank_actual={}

    for v in vertices:
        pagerank_actual[v]=1.0
    pagerank_previo=pagerank_actual.copy()

    for _ in range(iteraciones):
        for v in vertices:
            suma=0
            for w in grafo.adyacentes(v):
                suma+=pagerank_previo[w]/len(grafo.adyacentes(w))
            pagerank_actual[v]=(1-d)/n+d*suma
        pagerank_previo=pagerank_actual.copy()
    
    return pagerank_actual

def pagerank_personalizado(grafo: Grafo, vertices_inicio):  
    largo=100
    cantidad_random_walks=52
    
    rankings = {}
    for v in grafo.obtener_vertices():
        rankings[v]=0.0
    
    for _ in range(cantidad_random_walks):
        actual=random.choice(vertices_inicio)
        valor_actual=1.0
        for _ in range(largo):
            adyacentes =grafo.adyacentes(actual)
            cant_adyacentes=len(adyacentes)
            if cant_adyacentes==0:
                break
            siguiente=random.choice(adyacentes)
            valor_propagado = valor_actual/cant_adyacentes
            rankings[siguiente]+= valor_propagado

            actual=siguiente
            valor_actual=valor_propagado
    return rankings

