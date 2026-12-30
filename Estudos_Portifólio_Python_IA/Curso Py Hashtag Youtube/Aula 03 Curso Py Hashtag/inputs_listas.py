faturamento = input("Preencha com o faturamento (apenas números)")
faturamento = faturamento.replace("R$", "").replace(",", ".")
faturamento = float(faturamento)
custo = 600

lucro = faturamento - custo
print(lucro)

vendas_dia1 = float(input("Vendas do Dia 1"))
vendas_dia2 = float(input("Vendas do dia 2"))
vendas_dos_doisdias = (vendas_dia1 + vendas_dia2)
print("Seu total de vendas foi de ", vendas_dos_doisdias, "Vendas!")







