import random 


class Poker():
    def __init__(self,jugadores=2):
        self.jugadores=jugadores
    
        
        #Mensaje de jugadores
        print(f"Numero de jugadores: {self.jugadores}")
        
        #Creamos a los jugadores
        jugadores = [f"jugador{n}" for n in range(1,jugadores+1)]
        print(jugadores)
        #jugadores = [Jugador(jg,int(input(f"{jg} Ingresa el dinero puta: "))) for jg in jugadores]
        jugadores = [Jugador(jg) for jg in jugadores]
        print(jugadores)
            
        #Mostramos los fondos de los jugadores
        for jg in jugadores:
            print(f"Fondos del {jg}")
            jg.mostrar_dinero()
        
        #Creamos la baraja
        baraja = Carta()
        
        #TODO : SISTEMA DE APUESTAS
        
        self.mano(jugadores,baraja)
        
        
    def mano(self,jugadores,baraja):
        
        #Repartimos cartas
        print("Repartiendo cartas...")
        
        
        #REpartimos las dos cartas
        #Podria usar un while para que lo haga dos veces pero creo que no hay que complicarse tanto, no se que sea lo correcto
        for jg in jugadores:
            jg.add(baraja.repartir())
        for jg in jugadores:
            jg.add(baraja.repartir())
        
        #mostramos las manos
        for jg in jugadores:
            jg.mostrar_hand()
            
        #mostramos estados
        for jg in jugadores:
            jg.mostrar_estado()
            
        
        
        #river
        cartas_mesa = baraja.river()
        #mostramos river
        print(cartas_mesa)
        
            
        #TODO apuesta
        
        cartas_mesa.append(baraja.repartir())
        print(cartas_mesa)        

        #TODO apuesta
        
        cartas_mesa.append(baraja.repartir())
        print(cartas_mesa)        

        #TODO apuesta
        
                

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
    
Poker()