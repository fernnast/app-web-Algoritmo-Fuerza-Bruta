from administrador import Administrador
from puntos import Punto, generar_punto
from nicegui import ui, app
from matplotlib import pyplot as plt
from tempfile import SpooledTemporaryFile
from random import randint
import math

administrador = Administrador(nombre='CUCEI')
punto = Punto()
app.add_static_files('/csv', 'csv')


# --------------------------------------------------------------------------------------------------------------
def validar_datos_color(e):
    if e == "":
        return True
    try:
        numero = int(e)
        if 0 <= numero <= 255:
            return True
        else: 
            ui.notify("Entrada no valida, ingrese un valor entre 0 y 255", type='negative')
            return False
    except ValueError:
        ui.notify("Entrada no valida, ingrese un valor entre 0 y 255")
        return False
   
    
def validar_datos_posicion(e):
    if e == "":
        return True
    try:
        numero = int(e)
        if 0 <= numero <= 500:
            return True
        else: 
            ui.notify("Coordenada no valida, ingrese un valor entre 0 y 500", type='negative')
            return False
    except ValueError:
        ui.notify("Coordenada no valida, ingrese un valor entre 0 y 500")
        return False
    
    
def validar_datos_radio(e):
    if e == "":
        return True
    try:
        numero = int(e)
        if 5<= numero <= 50:
            return True
        else: 
            ui.notify("Radio no valido, ingrese un valor entre 5 y 50", type='negative')
            return False
    except ValueError:
        ui.notify("Radio no valido, ingrese un valor entre 5 y 50")
        return False
    
    
def validar_datos_id(e):
    if e == "":
        return True
    try:
        numero = int(e)
        if numero >= 0:
            return True
        else: 
            ui.notify("ID no valida, ingrese valores numericos >= 0", type='negative')
            return False
    except ValueError:
        ui.notify("ID no valida, ingrese valores numericos >= 0")
        return False
    
def mostrar_tabla():
    administrador.mostrar_tabla()
    tabla.rows = [punto.to_dict() for punto in administrador.puntos]
    
def limpiar():
    administrador.limpiar()  
    
def limpiar_puntos():
    with plot:
        plt.cla()
        plt.xlim(0, 500)  
        plt.ylim(0, 500)  
    
def distancia(punto1, punto2):
    return math.sqrt((punto2.posicionX - punto1.posicionX)**2 + (punto2.posicionY - punto1.posicionY)**2)
    
def fuerza_bruta(puntos):
    resultante = []
    i=0
    while i < len(puntos):
        punto_i = puntos[i]
        distancia_minima = math.inf
        j=0
        punto_d = None
        while j < len(puntos):
            punto_j = puntos[j]
            if i != j:
                distancia_comparada = distancia(punto_i, punto_j)
                if distancia_comparada < distancia_minima:
                    distancia_minima = distancia_comparada
                    punto_d = punto_j
            j = j+1
        resultante.append((punto_i, punto_d))
        i = i+1
    return resultante
        
def dibujar_punto():
    with plot:
        for point in administrador.puntos:
            color_1 = [point.red, point.green, point.blue]
            plt.scatter(point.posicionX, point.posicionY, color=color_1, s=point.radio, alpha=0.6)

def dibujar_fuerza_bruta(puntos):
    with plot:
        resultante = fuerza_bruta(puntos)
        for punto_i, punto_d in resultante:
            plt.plot([punto_i.posicionX, punto_d.posicionX], [punto_i.posicionY, punto_d.posicionY])
    
def dibujar_aleatorio():
    with plot:
        random_color = (randint(0, 255))/255
        random_color2 = (randint(0, 255))/255
        random_color3 = (randint(0, 255))/255
        x = randint(0, 500)
        y = randint(0, 500)
        color1 = [random_color, random_color2, random_color3]
        radio = randint(5, 50)
        plt.scatter(x, y, color=color1, s=radio, alpha=0.6)
    
def guardar():
    administrador.guardar()
    ui.download('/csv/puntos.csv')

def generar():
    administrador.generar()

def actualizar_valores_rgb(e):
    rgb_actualizado = float(e) / 255
    return round(rgb_actualizado, 2)

def guardar_datos(e):
    administrador.insertar_final(Punto(
        id=int(id_input.value),
        posicionX=int(posicionX_input.value),
        posicionY=int(posicionY_input.value),
        radio=int(radio_input.value),
        red=round((float(red_input_255.value) /255), 2),
        green=round((float(green_input_255.value) /255), 2),
        blue=round((float(blue_input_255.value) /255), 2)
    ))
    ui.notify("Punto guardado con éxito.", type="positive")

def recuperar(e):
    ui.notification('se subió el archivo ' + e.name)
    content: SpooledTemporaryFile = e.content
    with open('./temp/' + e.name, 'wb') as temp:
        temp.write(content.read())
    administrador.recuperar(nombre='./temp/'+e.name)
# --------------------------------------------------------------------------------------------------------------

ui.query('body').style('background-color:#caf0f8;')
classes = 'w-full items-center justify-center'
style = 'aling-items:center; justify-content:center; border: 1px solid black; border-radius: 8px'
tail = 'w-full ml-5 mr-5'

with ui.header():
    ui.label('|CUCEI|  ' + 'Adiministracion de puntos')


with ui.row().classes("w-full pb-2").style(style):
    ui.label('Agrega un Punto')
    ui.separator()

with ui.row().classes(classes):
    ui.label('ID:')
    id_input = ui.input(on_change= lambda e: validar_datos_id(e.value), placeholder="0-1000", value=0).props('type=number')
    
with ui.row().classes(classes):
    ui.label('X:')
    posicionX_input = ui.input(on_change= lambda e: validar_datos_posicion(e.value), placeholder="0-500", value=0).props('type=number')
    
with ui.row().classes(classes):
    ui.label('Y:')
    posicionY_input = ui.input(on_change= lambda e: validar_datos_posicion(e.value), placeholder="0-500", value=0).props('type=number')
    
with ui.row().classes(classes):
    ui.label('Radio:')
    radio_input = ui.input(on_change= lambda e: validar_datos_radio(e.value), placeholder="5-50", value=5).props('type=number')
    # ui.separator().style('border: 1px solid black')
    
with ui.row().classes(classes):
    ui.label('RGB').style('w-full justify-content:center; aling-items:center; border:1px solid black; border-radius:8px;')
    
with ui.row().classes(classes):
    ui.label('Red:')
    red_input_255 = ui.input(on_change = lambda e: validar_datos_color(e.value), placeholder="0-255", value="0").props('type=number')
    
    ui.label('Green')
    green_input_255 = ui.input(on_change = lambda e: validar_datos_color(e.value), placeholder="0-255", value="0").props('type=number')
    
    ui.label('Blue')
    blue_input_255 = ui.input(on_change = lambda e: validar_datos_color(e.value), placeholder="0-255", value="0").props('type=number')
    

with ui.row().classes(classes):
    ui.button('Guardar', on_click=guardar_datos)
    ui.button('Mostrar', on_click=mostrar_tabla)
    ui.button('Respaldar', on_click=guardar)
    ui.upload(label='Recuperar', on_upload = lambda e: recuperar(e))


with ui.row().classes(classes):
    ui.button('Generar tabla', on_click = lambda: generar() or mostrar_tabla())
    ui.button('Dibujar los Puntos', on_click= lambda: dibujar_punto())
    ui.button('Encontrar punto cercano', on_click= lambda: dibujar_fuerza_bruta(administrador.puntos))
    ui.button('Generar puntos', on_click=dibujar_aleatorio)
    ui.button('Start', on_click= lambda: timer.activate())
    ui.button('Stop', on_click= lambda: timer.deactivate())
    ui.button('Limpiar tabla', on_click = lambda: limpiar() or mostrar_tabla())
    ui.button('Limpiar puntos', on_click=limpiar_puntos)

with ui.row().classes(classes):
    reverse = ui.checkbox('Descendente')
    ui.button('Ordenar ID', on_click= lambda: administrador.ordenar_id(reverse.value) or mostrar_tabla())
    ui.button('Ordenar PosicionX', on_click= lambda: administrador.ordenar_posicionX(reverse.value) or mostrar_tabla())
    ui.button('Ordenar PosicionY', on_click= lambda: administrador.ordenar_posicionY(reverse.value) or mostrar_tabla())
    ui.button('Ordenar Radio', on_click= lambda: administrador.ordenar_radio(reverse.value) or mostrar_tabla())
    ui.button('Ordenar color rojo', on_click= lambda: administrador.ordenar_colorRed(reverse.value) or mostrar_tabla())
    ui.button('Ordenar Color verde', on_click= lambda: administrador.ordenar_colorGreen(reverse.value) or mostrar_tabla())
    ui.button('Ordenar Color Azul', on_click= lambda: administrador.ordenar_colorBlue(reverse.value) or mostrar_tabla())

with ui.row().classes(classes):
    tabla = ui.table(
        columns=[
                    {'name': 'ID', 'label': 'ID', 'field': 'id'},
                    {'name': 'PosicionX', 'label': 'CoordX', 'field': 'Xposicion'}, 
                    {'name': 'PosicionY', 'label': 'CoordY', 'field': 'Yposicion'},
                    {'name': 'Radio', 'label': 'Radio', 'field': 'radio'},
                    {'name': 'ColorRojo', 'label': 'Rojo', 'field': 'red'},
                    {'name': 'ColorVerde', 'label': 'Verde', 'field': 'green'},
                    {'name': 'ColorAzul', 'label': 'Azul', 'field': 'blue'}
                    ], 
        rows=[]
    )
    with ui.pyplot(figsize=(4,4), close=False) as plot:
        plt.xlim(0, 500)
        plt.ylim(0, 500)
        plt.gca().set_facecolor('#E9D8A6')
        

timer = ui.timer(0.5, callback=dibujar_aleatorio, active=False)



ui.run()    

        # self.id = id
        # self.posicionX = posicionX
        # self.posicionY = posicionY
        # self.radio = radio
        # self.red = red
        # self.green = green
        # self.blue = blue
