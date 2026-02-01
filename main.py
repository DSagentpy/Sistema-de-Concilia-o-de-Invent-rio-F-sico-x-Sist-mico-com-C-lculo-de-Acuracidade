from src.carregar_dados import (
    carregar_estoque_sistemico,
    carregar_inventario_fisico,
)
from src.tratamento_dados import validar_dados, remover_duplicidades

from src.conciliacao import conciliar_estoques

from src.indicadores import calcular_indicadores

from src.relatorios import gerar_relatorios

estoque_sistemico = carregar_estoque_sistemico(
    "data/bruto/estoque_sistemico.csv"
)

inventario_fisico = carregar_inventario_fisico(
    "data/bruto/inventario_fisico.csv"
)

estoque_sistemico = validar_dados(estoque_sistemico, "sistema")
inventario_fisico = validar_dados(inventario_fisico, "fisico")

estoque_sistemico = remover_duplicidades(estoque_sistemico)
inventario_fisico = remover_duplicidades(inventario_fisico)



conciliado = conciliar_estoques(
    estoque_sistemico,
    inventario_fisico
)



print(conciliado[[
    "codigo_produto",
    "quantidade_sistema",
    "quantidade_fisica",
    "diferenca",
    "status"
]].head(10))


indicadores = calcular_indicadores(conciliado)

gerar_relatorios(conciliado, indicadores)

print("\n✅ Relatórios gerados com sucesso na pasta /reports")

print("\n📊 INDICADORES DE ACURACIDADE")
for chave, valor in indicadores.items():
    print(f"{chave}: {valor}")


print(estoque_sistemico.head())
print(inventario_fisico.head())
