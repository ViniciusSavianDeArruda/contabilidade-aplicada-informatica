# Valores
receita_bruta = 450000
devolucoes = 12000
icms = 81000
pis_cofins = 16500


# Cálculo da Receita Líquida
receita_liquida = (
    receita_bruta
    - devolucoes
    - icms
    - pis_cofins
)

print("-" * 40)
print("-" * 40)
print("-" * 40)
print(f"Receita Líquida: R$ {receita_liquida:,.2f}")
print("-" * 40)
print("-" * 40)

custo = 180000


# Cálculo da Margem
conta_custo = (
    receita_bruta
    - devolucoes
    - icms
    - pis_cofins
    - custo
)

print("-" * 40)
print("-" * 40)
print("-" * 40)
print(f"Margem de contribuicao: R$ {conta_custo:,.2f}")
print("-" * 40)
print("-" * 40)


encargos_sociais_fgts_inss = 12500
aluguel_de_imoveis = 8000
energia_eletrica_e_agua = 3200
despesas_com_marketing = 15000
comissoes_de_vendedores = 9000
fretes_sobre_vendas = 4500
despesas_com_manutencao = 2800
depreciacao_e_amortizacao = 5500
despesas_financeiras_juros_passivos = 3800
despesas_bancarias_e_tarifas = 1200
salario = 45000
IRPJ = 8400
CSLL = 3050
ativos = 2100
ots_receitas = 4000


resultado_operacional = (
    conta_custo
    - encargos_sociais_fgts_inss
    - aluguel_de_imoveis
    - energia_eletrica_e_agua
    - despesas_com_marketing
    - comissoes_de_vendedores
    - fretes_sobre_vendas
    - despesas_com_manutencao
    - depreciacao_e_amortizacao
    - despesas_financeiras_juros_passivos
    - despesas_bancarias_e_tarifas
    - salario
    + ativos
    +ots_receitas

)

print("-" * 40)
print("-" * 40)
print("-" * 40)
print(f"resultado operacional: R$ {resultado_operacional:,.2f}")

IRPJ = 8400
CSLL=3050


resultado_liquido = (
    resultado_operacional
    -IRPJ
    -CSLL

)

print("-" * 40)
print("-" * 40)
print("-" * 40)
print(f"resultado operacional: R$ {resultado_liquido:,.2f}")
