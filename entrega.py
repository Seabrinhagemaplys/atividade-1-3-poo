from abc import ABC, abstractmethod

class Entrega(ABC):
    def __init__(self, codigo: str, distancia: float):
        if not isinstance(codigo, str):
            raise TypeError("Tipo Invalido!")
        self.codigo = codigo
        
        if distancia < 0:
            raise ValueError("Valor invalido")
        self.distancia = distancia

    @abstractmethod
    def calcularCustoEntrega(self):
        pass