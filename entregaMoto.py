from entrega import Entrega

class EntregaMoto(Entrega):
    def __init__(self, codigo: str, distancia: float):
        super().__init__(codigo, distancia)
    
    def calcularCustoEntrega(self):
        return self.distancia