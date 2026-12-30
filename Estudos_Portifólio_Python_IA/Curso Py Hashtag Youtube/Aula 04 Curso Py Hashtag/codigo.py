faturamento = 1000
custo = 600
lucro = faturamento - custo

    #if condicao/comparação:
    # o que eu quero que aconteça se a condição for verdadeira

    #else:
    # o que acontece se a condição não for verdadeira

if lucro >= 0:
    print("Lucro de ", lucro)
    print("Deu Lucro")
else:
    print("Prejuizo de", lucro)
    print("Deu prejuízo")

print("Acabou")

# Exemplo 1 Inserir Dados em uma lista, se o produto já existir então mostrar a lista, senão, adicionar o produto na lista


produtos = ["Iphone", "ipad", "airpod"]
novo_produto = input("Digite o nome do produto:")

if novo_produto in produtos:
    print("Produto já existe")
else:
    print(f"{novo_produto} cadastrado com sucesso")
    produtos.append(novo_produto)

print(produtos)

# Exemplo 2 : bonus dos funcionários se as vendas forem maiores que 15000 ele ganha 500 de bonus
# se as vendas forem entre 5000 e 15000, então ele ganha 100 de bonus 
# se as vendas forem menores que 5000 então ele não ganha bonus


vendas = 17000

if vendas >= 15000:
    bonus = 500
else:
    bonus = 0

print(f"Bonus do funcionario: {bonus}")

if vendas >= 15000:
    bonus = 500
elif vendas >= 5000:
    bonus = 1000
else:
    bonus = 0

print(f"Bonus do funcionario: {bonus}")

# Exemplo 3 
# bonus dos funcionários se as vendas forem maiores que 15000 ele ganha 500 de bonus
# se as vendas forem entre 5000 e 15000, então ele ganha 100 de bonus 
# se as vendas forem menores que 5000 então ele não ganha bonus
# so ganha bonus se as vendas totais da empresa forem maiores do que 100000

vendas_empresa = 200000
meta_empresa = 100000
vendas_funcionario = 16000

if vendas_funcionario >= 15000 and vendas_empresa >= meta_empresa:
    bonus = 500
elif vendas_funcionario >= 5000 and vendas_empresa >= meta_empresa:
    bonus = 100
else: 
    bonus = 0

print(f"Bonus do funcionario: {bonus}")









