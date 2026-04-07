from entregaMoto import EntregaMoto
from entregaCaminhao import EntregaCaminhao
from entrega import Entrega

entregaDeMoto = EntregaMoto("2024015748", float(240))
EntregaDeCaminhao = EntregaCaminhao("21212X42", float(35), float(10))
entregaGenerica = Entrega("21212121", 10)

print(f"A entrega de moto com codigo {entregaDeMoto.codigo} teve custo de {entregaDeMoto.calcularCustoEntrega()}")

print(f"A entrega de caminhao com codigo {EntregaDeCaminhao.codigo} teve custo de {EntregaDeCaminhao.calcularCustoEntrega()}")