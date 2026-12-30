# vendas: 
# bonus 1: R$2 por venda
# bonus 2: 1% do valor de vendas

def calcular_bonus(lista_vendas):
    bonus_1 = 2 * len(lista_vendas)
    bonus_2 = 0.01 * sum(lista_vendas)
    return bonus_1, bonus_2

#vendas = [100, 250, 400, 1000]
#bonus_1, bonus_2 = calcular_bonus(vendas)
# unpacking da tupla
#print(bonus_1)
#print(bonus_2)

# lista_telas = [(1090, 1080), (2140,  1080)]
# for altura, largura in lista_telas:
# print(altura, largura)

vendas = {
    "André": [1000, 500, 300, 5000, 1500, 80, 3000],
    "Andressa": [1500, 9000, 300, 150, 1500, 120, 130, 55, 500, 8500],
    "Alan": [800, 100],
    "Ana": [800, 900, 950, 1200, 1600, 130, 50, 50, 50, 50, 65, 60, 70, 70, 70, 200, 180, 100, 120, 110, 130, 140],
}

# bonus de cada funcionario
# total de bonus 1 pago aos funcionarios
# total de bonus 2 pago aos funcionarios 
total_bonus1 = 0
total_bonus2 = 0

for vendedor in vendas:
    bonus_1, bonus_2 = calcular_bonus(vendas[vendedor])
    print(f"Vendedor: {vendedor}. Bonus1: {bonus_1}. Bonus2: {bonus_2}")
    total_bonus1 = total_bonus1 + bonus_1
    total_bonus2 = total_bonus2 + bonus_2

print("Total Bonus 1:", total_bonus1)
print("Total bonus 2:", total_bonus2)
print("Total Bonus Geral:", total_bonus1 + total_bonus2)

funcionario = input("Qual funcionário deseja consutar os bonus totais?").strip().title()

if funcionario in vendas:
    b1_func, b2_func = calcular_bonus(vendas[funcionario])
    print(f"---Detalhe: {funcionario} ---")
    print(f"Total Bonus 1 ({funcionario}): {b1_func}")
    print(f"Total Bonus 2 ({funcionario}): {b2_func}")
    print(f"Total Geral ({funcionario}): {b1_func + b2_func}")
else:
    print("Funcionário não encontrado.")

