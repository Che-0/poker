import random 
class Carta:
    def __init__(self):
        
        #Creamos la baraja
        palos = ["Corazones", "Diamantes", "Tréboles", "Picas"]
        valores = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
        self.baraja = [(palo,valor) for palo in palos for valor in valores]
        
        #Con random.shuffle la mezclamos
        random.shuffle(self.baraja)

    
    def repartir(self):
        
        #eliminamos la ultmia carta de la lista simulando que se repartio
        return(self.baraja.pop())

    def river(self):
        
        #eliminamos las 3 ultimas para sacar el river
        return [self.baraja.pop() for _ in range(3)]
        
    def mostrar(self):
        print(self.baraja)