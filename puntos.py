from random import randint

class Punto:
    def __init__(self, id=0, posicionX=0, posicionY=0, radio=0, red=0.0, green=0.0, blue=0.0) -> None:
        self.id = id
        self.posicionX = posicionX
        self.posicionY = posicionY
        self.radio = radio
        self.red = red
        self.green = green
        self.blue = blue
        
    def __repr__(self) -> str:
        return 'ID: ' + str(self.id) + ' PosicionX: ' + str(self.posicionX) + ' PosicionY: ' + str(self.posicionY) + ' Radio: ' + str(self.radio )+ ' Red: ' + str(self.red) + ' Green: ' + str(self.green) + ' Blue: ' + str(self.blue)
    
    def to_dict(self):
        return{
            'id': self.id,
            'Xposicion': self.posicionX,
            'Yposicion': self.posicionY,
            'radio': self.radio,
            'red': self.red,
            'green': self.green,
            'blue': self.blue
        }
    
def generar_punto() -> Punto:
    for i in range(1):
        id = randint(0, 1000)
        x = randint(0, 500)
        y = randint(0, 500)
        radio = randint(5, 50)
        red = round((randint(0, 255)/255), 2)
        green = round((randint(0, 255)/255), 2)
        blue = round((randint(0, 255)/255), 2) 
        return Punto(id=id,
                    posicionX=x,
                    posicionY=y,
                    radio=radio,
                    red = red,
                    green=green,
                    blue=blue)
            