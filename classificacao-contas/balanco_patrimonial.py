import pandas as pd

#armazenamento dos dados
dados = [
    ("Caixa e Bancos", 25000),
    ("Aplicações Financeiras", 15000),
    ("Clientes a Receber", 58000),
    ("Estoque de Produtos", 72000),
    ("Cartões a Receber", 10000),
    ("Móveis e Utensílios", 5000),
    ("Máquinas e Equipamentos", 150000),
    ("Veículos", 85000),
    ("Softwares e Marcas", 40000),
    ("Imóveis", -20000),
    ("Fornecedores Nacionais", 45000),
    ("Empréstimos Bancários", 32000),
    ("Salários e Encargos a Pagar", 22500),
    ("Impostos a Recolher", 12000),
    ("Dividendos a Pagar", 8500),
    ("Financiamento de Veículos", 60000),
    ("Empréstimos de Sócios", 50000),
    ("Capital Social", 200000),
    ("Fornecedor Internacional", 30000),
    ("Lucros Acumulados", 20000),
]

df = pd.DataFrame(dados, columns=["Conta", "Valor"])


def classificar_conta(conta):
    ativos = [
        "Caixa e Bancos", "Aplicações Financeiras", "Clientes a Receber",
        "Estoque de Produtos", "Cartões a Receber", "Móveis e Utensílios",
        "Máquinas e Equipamentos", "Veículos", "Softwares e Marcas", "Imóveis"
    ]

    passivos = [
        "Fornecedores Nacionais", "Empréstimos Bancários",
        "Salários e Encargos a Pagar", "Impostos a Recolher",
        "Dividendos a Pagar", "Financiamento de Veículos",
        "Empréstimos de Sócios", "Fornecedor Internacional"
    ]

    patrimonio_liquido = [
        "Capital Social", "Lucros Acumulados"
    ]

    if conta in ativos:
        return "Ativo"
    elif conta in passivos:
        return "Passivo"
    elif conta in patrimonio_liquido:
        return "PL"
    else:
        return "Desconhecido"


df["Classificacao"] = df["Conta"].apply(classificar_conta)

ativos_total = df[df["Classificacao"] == "Ativo"]["Valor"].sum()
passivos_total = df[df["Classificacao"] == "Passivo"]["Valor"].sum()
pl_total = df[df["Classificacao"] == "PL"]["Valor"].sum()

resultado = ativos_total - passivos_total - pl_total


print(df)
print("\nTotais:")
print(f"Ativos: {ativos_total:,.2f}")
print(f"Passivos: {passivos_total:,.2f}")
print(f"Patrimônio Líquido: {pl_total:,.2f}")
print(f"\nEquação Fundamental (A - P - PL): {resultado:,.2f}")

if resultado == 0:
    print("Balanço está equilibrado!")
else:
    print("Balanço NÃO está equilibrado conforme os dados fornecidos.")
