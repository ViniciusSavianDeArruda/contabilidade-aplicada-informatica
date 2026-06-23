# Receitas
receita_vendas = 320000
receita_servicos = 80000
receitas_financeiras = 1500

# Deduções
devolucoes = 5500
impostos = 34000

# Custos
cmv = 145000
csp = 15000

# Despesas operacionais
pro_labore = 18000
salarios = 35000
fgts = 2800
aluguel = 12000
material = 1500
internet = 850
fretes = 4200
taxas_cartao = 6500
marketing = 9000
honorarios = 2200
manutencao = 1800

# Despesas financeiras
despesas_financeiras = 3500
tarifas_bancarias = 2500


# 1. Receita Bruta
receita_bruta = receita_vendas + receita_servicos

# 2. Receita Líquida
receita_liquida = (
    receita_bruta
    - devolucoes
    - impostos
)

# 3. Lucro Bruto
lucro_bruto = (
    receita_liquida
    - cmv
    - csp
)

# 4. Margem de Contribuição
margem_contribuicao = (
    receita_liquida
    - cmv
    - csp
    - fretes
    - taxas_cartao
)

# 5. EBITDA
ebitda = (
    lucro_bruto
    - pro_labore
    - salarios
    - fgts
    - aluguel
    - material
    - internet
    - fretes
    - taxas_cartao
    - marketing
    - honorarios
    - manutencao
)

# 6. Lucro Total / Lucro Líquido
lucro_total = (
    ebitda
    + receitas_financeiras
    - despesas_financeiras
    - tarifas_bancarias
)

# Exibição dos resultados
faturamento = receita_servicos + receita_vendas

print(f"Receita Líquida: R$ {receita_liquida:,.2f}")
print(f"EBITDA: R$ {ebitda:,.2f}")
print(f"Lucro Total (Lucro Líquido): R$ {lucro_total:,.2f}")
print(f" {(lucro_total / faturamento) * 100:,.1f}%")
