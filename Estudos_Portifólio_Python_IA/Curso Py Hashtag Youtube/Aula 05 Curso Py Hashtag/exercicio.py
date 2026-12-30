# 1 tabela de preços 9dicionario0 e lista de frete gratis

catalogo = {"paquimetro": 180.00, "micrometro": 320.50, "chave de fenda": 450.00, "jogo de brocas":95.00}

frete_gratis = ["chave de fenda", "micrometro"]

# 2 perguntando o novo produto e limpando o texto 

novo_produto = input("Qual novo produto deseja cadastrar?").strip().lower()
novo_preco = float(input("Qual o preço do produto: "))

# 3 guardando o novo item na tabela de preços 
catalogo[novo_produto] = novo_preco

# 4 coletando os dados do pedido do cliente

cliente = input("Nome do Cliente: ").strip().title()
produto_escolhido = input("Produto desejado: ").strip().lower()
quantidade = int(input("Qual a quantidade desejada do produto: "))

print(f"Pedido registrado: {cliente} deseja {quantidade}x {produto_escolhido}")

# 5 verificando se o produto existe no catálogo
# 5. Verificando se o produto existe e calculando tudo
if produto_escolhido in catalogo:
    preco_unitario = catalogo[produto_escolhido]
    subtotal = preco_unitario * quantidade

    # Regra do desconto (10% se subtotal >= 500 OU quantidade > 3)
    if subtotal >= 500 or quantidade > 3:
        desconto = subtotal * 0.10
    else:
        desconto = 0.00

    # Regra do frete (olha se o produto está na lista frete_gratis)
    if produto_escolhido in frete_gratis:
        frete = 0.00
    else:
        frete = 25.00

    total = subtotal - desconto + frete

    print("\n--- RESUMO DO PEDIDO ---")
    print(f"Cliente: {cliente}")
    print(f"Produto: {produto_escolhido} ({quantidade}x)")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Frete: R$ {frete:.2f}")
    print(f"Total a pagar: R$ {total:.2f}")
else:
    print("Produto não encontrado.")
    print("Produtos disponíveis:", list(catalogo.keys()))
    