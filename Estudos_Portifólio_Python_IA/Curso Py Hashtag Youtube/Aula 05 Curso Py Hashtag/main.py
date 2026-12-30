lista_produtos = ["ipad", "iphone", "airpod"]
lista_precos = [7000, 5000, 2000]

dic_produtos = {"ipad": 7000, "iphone": 5000, "airpod": 2000}

# pegar um item 

produto = "iphone"
posicao = lista_produtos.index(produto)
preco = lista_precos[posicao]
print(produto, preco)

print(dic_produtos["ipad"])

dic_vendas = {"lira": [1000, 500, 1500], "joao": [500, 400, 500]}
print(dic_vendas["lira"])

# adiconar um item
# editar um item

dic_produtos["iphone"] = dic_produtos["iphone"] * 1.1
dic_produtos["mackbook"] = 12000
print(dic_produtos)

# remover um item
item_removido = dic_produtos.pop("mackbook")
print(dic_produtos)
print(item_removido)

# verificar um item no dicionário

print("iphone" in dic_produtos)
print("iphone" in dic_produtos.keys())
print(2000 in dic_produtos.values())

produtos = list(dic_produtos.keys())
print(produtos)

preços = list(dic_produtos.values())
print(preços)

# contagem de itens no dicinário
qtd = len(dic_produtos)
print(qtd)

# Exercício

dic_produtos = {"ipad": 7000, "iphone": 5000, "airpod": 2000, "mackbook": 12000, "apple wathc": 5000}

produto_buscado = input("DIGITE O NOME DO PRODUTO")

produto_buscado = produto_buscado.lower()
produto_buscado = produto_buscado.strip()

if produto_buscado in dic_produtos:
    preço = dic_produtos[produto_buscado]
    print("O produto foi encontrado!")
    print(f" O produto {produto_buscado} custa R$ {preço}")
else:
    print("O Produto não foi encontrado!")
    