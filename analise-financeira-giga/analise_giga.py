faturamento = 15000

# custos
custos = 6000 + 800

# despesas
despesas = 750 + 750 + 1200 + 3000 + 250 + 150

# fixos e variáveis
gastos_variaveis = 750 + 750 + 800
gastos_fixos = 6000 + 1200 + 3000 + 250 + 150

# margem de contribuição
mc = faturamento - gastos_variaveis
mc_pct = mc / faturamento

# ponto de equilíbrio
ponto_equilibrio = gastos_fixos / mc_pct

# lucro
lucro = faturamento - (gastos_fixos + gastos_variaveis)

# margem de segurança
margem_seguranca = (faturamento - ponto_equilibrio) / faturamento

print("ANÁLISE FINANCEIRA - GIGA\n")

print(f"Custos: R$ {custos:.2f}")
print(f"Despesas: R$ {despesas:.2f}")
print(f"Margem de contribuição: R$ {mc:.2f}")
print(f"Margem %: {mc_pct*100:.2f}%")
print(f"Ponto de equilíbrio: R$ {ponto_equilibrio:.2f}")
print(f"Lucro: R$ {lucro:.2f}")
print(f"Margem de segurança: {margem_seguranca*100:.2f}%")

print("\nANÁLISE:")
if lucro > 0:
    print("O contrato é lucrativo.")
else:
    print("O contrato não é lucrativo.")
