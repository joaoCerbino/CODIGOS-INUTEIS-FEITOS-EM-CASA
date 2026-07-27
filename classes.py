class calculadora:
    def __init__(self):
        pass
    
    def soma(self,a,b):
        return a + b
    
    def sub(self,a,b):
        return a - b
    
    def mult(self,a,b):
        return a * b

    def divi(self,a,b):
        return a / b

class predio:
    def __init__(self,lat,lon):
        self.lat = lat
        self.lon = lon

pp = predio(90,10)

joj = calculadora()

print(joj.mult(pp.lat,pp.lon))