import jugada
class Jugador():
    
    def __init__(self,name="ds",dinero=1000):
        self.name=name
        self.dinero=dinero
        #Las cartas que tendra el jugador
        self.hand=[]
        #para saber si esta jugando
        #vivo - Tiene fondos y sigue jugando
        #Muerto - se fue a la chingada y ya no juega ni es considerado
        #fold - se fue fold de chill
        self.estado = "vivo"
        self.ciega = "chica"
    
    #Agregamos una carta a la mano del jugador (la tupla de ("palo",valor)))
    def add(self,carta):
        self.hand.append(carta)

    def mostrar_hand(self):
        print(self.hand)
    
    def __repr__(self):
        #para que en vez de salir el objeto como <__main__.Jugador object at 0x7f699a35b810>
        #Salga el name del jugador
        return f"{self.name}"

    #mostrar fondos/dinero
    def mostrar_dinero(self):
        print( f"{self.dinero}")
    #mostramos el estado
    def mostrar_estado(self):
        print( f"{self.estado}")
    #cambiamos estado
    def cambiar_estadoM(self):
        self.estado = "muerto"
    def cambiar_estadoF(self):
        self.estado = "fold"
    #TODO: PENSAR EN EL ESTADO VIVO
    
    #jugada
    def comprobar(self):
        jugada.analizar2(self.hand)
            
    