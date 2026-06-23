import math

quantidade = 4000
preco_venda = 25

# custos variáveis
cvu = 6 + 1.5 + 0.5

# custos fixos
cft = 8000 + 12000 + 2000

# custo fixo unitário
cfu = cft / quantidade

# custo total
custo_total = cvu + cfu

# margem de contribuição
mc = preco_venda - custo_total - 1

# ponto de equilíbrio
pec = math.ceil(cft / mc)

print("BELLA ITÁLIA\n")

print(f"Custo variável unitário: R$ {cvu:.2f}")
print(f"Custo fixo total: R$ {cft:.2f}")
print(f"Custo fixo unitário: R$ {cfu:.2f}")
print(f"Custo total por unidade: R$ {custo_total:.2f}")
print(f"Margem de contribuição: R$ {mc:.2f}")
print(f"Ponto de equilíbrio: {pec} potes")
