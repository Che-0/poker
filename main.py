class Carta:
    def __init__(self, valor, palo)->"Lista":
        self.valor = valor
        self.palo = palo

    #def __repr__(self):
    #    return f"{self.valor} de {self.palo}"
    
    def valo4(self):
        return self.valor
    
    def repartir(self):
        #Obtenemos la longitud de la baraja
        print(f"La longitud de la baraja es: {len(self)}")



# Crear la baraja completa
palos = ["Corazones", "Diamantes", "Tréboles", "Picas"]
valores = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

baraja = [Carta(valor, palo) for palo in palos for valor in valores]

print(baraja[0].valo4())

baraja.repartir