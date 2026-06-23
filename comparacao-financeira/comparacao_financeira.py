def calcular_ano(ano, dados):
    receita_liquida = dados["receita"] - dados["simples"]

    margem_contr = receita_liquida - dados["cmv"]

    ebitda = (
        margem_contr
        - dados["despesa_adm"]
        - dados["despesa_energia"]
        - dados["despesa_mkt"]
        - dados["despesa_aluguel"]
        - dados["despesa_servico"]
        - dados["despesa_manutencao"]
    )

    situacao_liquida = (
        dados["caixa"]
        + dados["aplicacao"]
        + dados["cliente"]
        + dados["estoque_comp"]
        + dados["estoque_soft"]
        + dados["computadores"]
        + dados["marcas"]
        + dados["moveis"]
        - dados["fornecedores"]
        - dados["emprestimo"]
        - dados["imposto_pagar"]
        - dados["financiamento"]
        - dados["salarios"]
        - dados["capital"]
    )

    print(f"\n{ano}")
    print("-" * 40)
    print(f"Receita Líquida: R$ {receita_liquida:,.2f}")
    print(f"Margem de contribuição: R$ {margem_contr:,.2f}")
    print(f"EBITDA: R$ {ebitda:,.2f}")
    print(f"Situação líquida: R$ {situacao_liquida:,.2f}")
    print(f"Margem%: {((margem_contr / dados['receita']) * 100):,.2f}")


dados_2024 = {
    "caixa": 32000,
    "aplicacao": 15000,
    "cliente": 48000,
    "estoque_comp": 55000,
    "estoque_soft": 12000,
    "computadores": 40000,
    "marcas": 25000,
    "moveis": 4000,
    "capital": 100000,
    "receita": 145000,
    "simples": 15000,
    "fornecedores": 18000,
    "emprestimo": 12000,
    "imposto_pagar": 6000,
    "financiamento": 20000,
    "salarios": 14500,
    "cmv": 82000,
    "despesa_adm": 37500,
    "despesa_energia": 6200,
    "despesa_mkt": 4800,
    "despesa_aluguel": 12000,
    "despesa_servico": 8500,
    "despesa_manutencao": 1800,
}

dados_2025 = {
    "caixa": 18500,
    "aplicacao": 28000,
    "cliente": 74000,
    "estoque_comp": 42300,
    "estoque_soft": 18000,
    "computadores": 55000,
    "marcas": 25000,
    "moveis": 7500,
    "capital": 100000,
    "receita": 192000,
    "simples": 27000,
    "fornecedores": 22500,
    "emprestimo": 31000,
    "imposto_pagar": 11000,
    "financiamento": 10000,
    "salarios": 17200,
    "cmv": 108000,
    "despesa_adm": 46100,
    "despesa_energia": 8400,
    "despesa_mkt": 7100,
    "despesa_aluguel": 12000,
    "despesa_servico": 14300,
    "despesa_manutencao": 2600,
}

calcular_ano("2024", dados_2024)
calcular_ano("2025", dados_2025)
