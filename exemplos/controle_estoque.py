"""Controle de estoque simples para o canal Logística Sem Mistério.

Exemplo original e didático: cadastro por SKU, entradas, saídas,
saldo, alerta de estoque mínimo, ponto de reposição e curva ABC.
"""

from dataclasses import dataclass


@dataclass
class Produto:
    sku: str
    nome: str
    estoque_minimo: int
    consumo_diario: float
    prazo_entrega_dias: int
    valor_unitario: float
    saldo: int = 0

    @property
    def ponto_reposicao(self) -> float:
        """Consumo durante o prazo de entrega + estoque mínimo."""
        return self.consumo_diario * self.prazo_entrega_dias + self.estoque_minimo

    @property
    def valor_em_estoque(self) -> float:
        return self.saldo * self.valor_unitario

    @property
    def precisa_repor(self) -> bool:
        return self.saldo <= self.ponto_reposicao


produtos = {
    "PAR-001": Produto("PAR-001", "Caixa de parafusos", 20, 6, 3, 18.90),
    "LUV-002": Produto("LUV-002", "Luva de proteção", 30, 10, 2, 7.50),
    "FIT-003": Produto("FIT-003", "Fita adesiva", 12, 3, 4, 11.20),
    "ETQ-004": Produto("ETQ-004", "Etiqueta térmica", 50, 25, 2, 0.35),
}

movimentacoes = [
    ("PAR-001", "entrada", 100),
    ("LUV-002", "entrada", 80),
    ("FIT-003", "entrada", 40),
    ("ETQ-004", "entrada", 500),
    ("PAR-001", "saida", 65),
    ("LUV-002", "saida", 55),
    ("FIT-003", "saida", 18),
    ("ETQ-004", "saida", 420),
]

for sku, tipo, quantidade in movimentacoes:
    produto = produtos[sku]
    if tipo == "entrada":
        produto.saldo += quantidade
    elif tipo == "saida":
        if quantidade > produto.saldo:
            raise ValueError(f"Saldo insuficiente para {sku}")
        produto.saldo -= quantidade
    else:
        raise ValueError(f"Tipo de movimentação inválido: {tipo}")


def classificar_abc(itens):
    """Classifica por valor em estoque: A até 80%, B até 95%, C restante."""
    ordenados = sorted(itens, key=lambda p: p.valor_em_estoque, reverse=True)
    total = sum(p.valor_em_estoque for p in ordenados) or 1
    acumulado = 0
    resultado = {}
    for produto in ordenados:
        acumulado += produto.valor_em_estoque
        percentual = acumulado / total
        resultado[produto.sku] = "A" if percentual <= 0.80 else "B" if percentual <= 0.95 else "C"
    return resultado


classes = classificar_abc(produtos.values())

print("SKU      Produto                 Saldo  Mínimo  Ponto reposição  ABC  Situação")
for produto in produtos.values():
    situacao = "REPOR" if produto.precisa_repor else "OK"
    print(
        f"{produto.sku:<8} {produto.nome:<23} {produto.saldo:>5}  "
        f"{produto.estoque_minimo:>6}  {produto.ponto_reposicao:>15.0f}  "
        f"{classes[produto.sku]:>3}  {situacao}"
    )
