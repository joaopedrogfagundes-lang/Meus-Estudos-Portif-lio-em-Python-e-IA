faturamento = 1000
custo = 600

lucro = faturamento - custo
# texto = "O lucro foi de " + str(lucro) + " E o faturamento foi de " + str(faturamento)
texto = f"O lucro foi de R$ {lucro} e o faturamento foi de R$ {faturamento}"

print(texto)

email = " EMAIL_FALSO@GMAIL.COM  "

# print(email.lower()) # ajustar tudo em letras minusculas
# print(email.strip()) # ajustar espaços
email = email.lower()
email = email.strip()
print(email)

# tamanho do texto
print(len(email))

# pegar a posição
posicao = email.find("@") # encontrar a posição de um elemento do texto
print(posicao)

# pedaços de texto 
# print(email[11])
# print(email[11:13]) # extrai os caracteres do 11 ao 12
# print(email[11:]) # extrai do caracter 11 até o final do texto

servidor = email[posicao+1:]
print(servidor)

# trocar um pedaço do texto
novo_email = email.replace("@gmail.com", "@yahoo.com.br", 1)
# print(email.replace())
print(novo_email)

nome = "joão pedro"
nome = nome.capitalize() # transforma a primeira letra em maiuscula
print(nome)
nome = nome.title() # tranforma a primeira letra de cada nome em maiuscula
print(nome)
nome = nome.upper() # todas as letras maiusculas
print(nome)

# formatação numérica

faturamento = 1_000 # _ ajuda a vizualizar os números melhor
custo = 600

lucro = faturamento - custo
margem = lucro / faturamento
# texto = "O lucro foi de " + str(lucro) + " E o faturamento foi de " + str(faturamento)
texto = f"O lucro foi de R$ {lucro:,.2f} e o faturamento foi de R$ {faturamento:,.2f} e a margem foi de {margem:.0%}"

print(texto)

# exercicio

nome = "joao paulo lira"
email = "emailfalsodolira@gmail.com"

# descubra o servidor do email
posicao = email.find("@")
servidor_2 = email[posicao+1:]
print(servidor_2)

# descubra o 1 nome do usuario
nome = nome.title() 
# print(nome)

texto_primeiro_nome = nome.find(" ")
# print(posicao_primeiro_nome)

primeiro_nome = nome[:texto_primeiro_nome ]
print(primeiro_nome)

# criar uma mensagem personalizda dizendo "Usuario 1 foi cadastrado com sucesso no email tal"

mensagem_personalizada = f"O Usuário {primeiro_nome} foi cadastrado com sucesso no email: {email}"
print(mensagem_personalizada)











