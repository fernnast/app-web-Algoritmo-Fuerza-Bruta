from typing import List
from puntos import Punto, generar_punto
from random import randint

class Administrador:
    def __init__(self, nombre:str) -> None:
        self.nombre = nombre
        self.puntos: List[Punto] = []
        
    def insertar_final(self, punto:Punto):
        self.puntos.append(punto)
        
    def mostrar(self):
        print('agencia: ' + self.nombre)
        for punto in self.puntos:
            print(punto)
            
    def mostrar_tabla(self):
        headers = 'ID'.ljust(5) + 'Xposicion'.ljust(15) + 'Yposicion'.ljust(15) + 'radio'.ljust(9) + 'red'.ljust(7) + 'green'.ljust(10) + 'blue'.ljust(8)
        print(headers)
        print('_' * len(headers))
        for punto in self.puntos:
            id = str(punto.id).ljust(5)
            posicionX = str(punto.posicionX).ljust(15)
            posicionY = str(punto.posicionY).ljust(15)
            radio = str(punto.radio).ljust(9)
            red = str(punto.red).ljust(7)
            green = str(punto.green).ljust(10)
            blue = str(punto.blue).ljust(8)
            print(id+posicionX+posicionY+radio+red+green+blue)
            
    def guardar(self):
        with open('./csv/puntos.csv', 'w') as archivo:
            for punto in self.puntos:
                archivo.write(str(punto.id) + ',')
                archivo.write(str(punto.posicionX) + ',')
                archivo.write(str(punto.posicionY) + ',')
                archivo.write(str(punto.radio) + ',')
                archivo.write(str(punto.red) + ',')
                archivo.write(str(punto.green) + ',')   
                archivo.write(str(punto.blue) + '\n')
                
    def recuperar(self, nombre:str):
        with open(nombre, 'r') as archivo:
            for line in archivo:
                atributos = line.strip().split(',')
                punto = Punto(id=atributos[0], posicionX=atributos[1], posicionY=atributos[2], radio=atributos[3], red=atributos[4], green=atributos[5], blue=atributos[6])
                self.puntos.append(punto)
                
    def generar(self):
        for i in range(10):
            punto = generar_punto()
            self.insertar_final(punto)
            
    def limpiar(self):
        self.puntos.clear()
        
    def ordenar_id(self, reverse=False):
        self.puntos.sort(key= lambda punto: punto.id, reverse=reverse)
        
    def ordenar_posicionX(self, reverse=False):
        self.puntos.sort(key= lambda punto: punto.posicionX, reverse=reverse)
        
    def ordenar_posicionY(self, reverse=False):
        self.puntos.sort(key= lambda punto: punto.posicionY, reverse=reverse)
        
    def ordenar_radio(self, reverse=False):
        self.puntos.sort(key= lambda punto: punto.radio, reverse=reverse)
        
    def ordenar_colorRed(self, reverse=False):
        self.puntos.sort(key= lambda punto: punto.red, reverse=reverse)
        
    def ordenar_colorGreen(self, reverse=False):
        self.puntos.sort(key= lambda punto: punto.green, reverse=reverse)
        
    def ordenar_colorBlue(self, reverse=False):
        self.puntos.sort(key= lambda punto: punto.blue, reverse=reverse)
        
                
        # self.id = id
        # self.posicionX = posicionX
        # self.posicionY = posicionY
        # self.radio = radio
        # self.red = red
        # self.green = green
        # self.blue = blue