from entrega import Entrega

class EntregaCaminhao(Entrega):
    def __init__(self, codigo: str, distancia: float, taxa: float):
        super().__init__(codigo, distancia)
        if taxa < 0:
            raise ValueError("Valor inesperado!")
        self.taxa = taxa

    def calcularCustoEntrega(self):
        return self.distancia + self.taxa
