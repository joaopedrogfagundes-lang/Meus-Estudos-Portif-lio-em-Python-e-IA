print("Olá, por favor insira seus dados da partida!")
nome = input("Digite seu nome")
idade = int(input("Digite seu ano de nascimento"))
pontos = int(input("Quantidade de pontos"))
jogos = int(input("Quantidade de jogos"))
ano_atual = 2026

idade_total = ano_atual - idade

media_pontos = pontos / jogos


print ("Olá", nome,  "voce tem", idade_total, "anos")
print ("Voce fez", pontos, "e sua media de pontos por partida é de:", media_pontos, "pontos por partida")


       