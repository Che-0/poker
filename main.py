
from jugador import Jugador
from carta import Carta
import jugada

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
            jg.comprobar()
            jg.mostrar_hand()
            
        #TODO importoar jugada
        
       
            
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
        
                






    
Poker()