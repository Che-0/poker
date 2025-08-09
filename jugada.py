def analizar(a,b,*kwargs):
    print(a)
    print(b)
    for i in kwargs:
        print(i)
    print("LA longitud es: ", len(kwargs))        
        
#analizar(1,2,3,4,5,6,7)

def manitas(*kwargs):
    longitud = len(*kwargs)

#royalFlush
def royalFlush(cartasDadas):
    palo_igual = False
    escalera = False
         


def analizar2(x):
    corazones = []
    diamantes = []
    treboles  = []
    picas     = []
    
    
    print("Estoy en jugada putaaaaaaaaaa")
    print(x)
    for i in x:
        #print("palo: "+i[0])
        #print("numero: "+i[1])
        
        print(i)
        #print("numero: "+i[1])
        if i[0] == "Treboles":
            treboles.append(i)
            
        elif i[0] == "Diamantes":
            diamantes.append(i[0])
         
        elif i[0] == "Corazones":
            diamantes.append(i[0])
         
        elif i[0] == "Picas":
            diamantes.append(i[0])
    print("-----------")
    print(corazones)
    print(diamantes)
    print(treboles)
    print(picas)