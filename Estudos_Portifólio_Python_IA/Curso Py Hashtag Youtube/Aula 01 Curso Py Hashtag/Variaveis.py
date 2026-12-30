faturamento = 1100 # int

custo = 600

novas_vendas = 1000

imposto = 0.15 * faturamento

faturamento = faturamento + novas_vendas

lucro = faturamento - custo - imposto


print (imposto)
print("faturamento", faturamento)
print("Custo", custo)
print("Lucro", lucro)

menssagem = ("O faturamento do mes foi de 2100") #string
teve_lucro = True # boolean

margem_lucro = lucro / faturamento
print("Margem", margem_lucro)

# int = números inteiros
# float = números decimais
# strings = números escritos/textos
#boolean = booleanos (true or false)

# operadores especiais
# mod = %
# resto da divisão de um número pelo outro 
# 10 % 3
anos = int(310 / 12)
print(anos, "anos")

meses = 310 % 12
print(meses, "meses")

# floor division = //
print(310 // 12)



