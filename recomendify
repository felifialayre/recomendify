#!/usr/bin/env python3

from clase_recomendify import Recomendify
import sys


def main():
    argumentos = sys.argv
    if len(argumentos)!=2:
        print("El llamado debe ser del formato: ./recomendify archivo")
    recomendify = Recomendify(sys.argv[1])
    while True:
        try:
            entrada=input()
            procesar_linea(recomendify,entrada)
        except EOFError:
            break

def procesar_linea(recomendify: Recomendify, entrada):
    comandos={
        "camino":calcular_mostrar_camino,
        "mas_importantes":calcular_mostrar_mas_importantes,
        "recomendacion":calcular_mostrar_recomendacion,
        "ciclo":calcular_mostrar_ciclo,
        "rango":calcular_mostrar_rango
    }
    partes = entrada.strip().split()
    comando = partes[0]
    if comando in comandos:
        try:
            comandos[comando](recomendify," ".join(partes[1:]))
        except ValueError as e:
            print(f"{e}")
        except AttributeError as e:
            pass


def calcular_mostrar_camino(recomendify: Recomendify, entrada):
    camino=recomendify.hallar_camino(entrada)
    resultado=""
    for i in range(0,len(camino)):
        if i%4==0:
            resultado+=f"{camino[i]}"
        elif i%4==3:
            resultado+=f" --> tiene una playlist --> {camino[i]} --> donde aparece --> "
        elif i%4==1:
            resultado+=f" --> aparece en playlist --> {camino[i]} --> de --> "
        else:
            resultado+=(f"{camino[i]}")
    if resultado != "":
        print(f"{resultado}")
        return
    print("No se encontro recorrido")

def calcular_mostrar_mas_importantes(recomendify: Recomendify, entrada):
    mas_importantes = recomendify.hallar_mas_importantes(entrada)
    resultado="; ".join(mas_importantes)
    print(f"{resultado}")

def calcular_mostrar_recomendacion(recomendify: Recomendify, entrada):
    mas_importantes = recomendify.hallar_recomendacion(entrada)
    resultado="; ".join(mas_importantes)
    print(f"{resultado}")

def calcular_mostrar_ciclo(recomendify: Recomendify, entrada):
    ciclo=recomendify.hallar_ciclo(entrada)
    print(ciclo)
    if not ciclo:
        print(f"No se encontro recorrido")
    else:
        resultado=" --> ".join(ciclo)
        resultado+=(f" --> {ciclo[0]}")
        print(f"{resultado}")

def calcular_mostrar_rango(recomendify: Recomendify, entrada):
    rango=recomendify.hallar_rango(entrada)
    print(f"{rango}")

if __name__ == "__main__":
    main()