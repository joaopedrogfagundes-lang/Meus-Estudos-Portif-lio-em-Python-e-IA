# bibliotecas = pacotes de dados
# pip install pyautogui
# Passo a passo do seu programa
# Passo 1: Entrar no Sistema da empresa
# Passo 2: Fazer login
# Passo 3: Abrir a base de Dados
# Passo 4: Cadastrar um produto
# Passo 5: Repetir o passo 4 para cadastrar mais produtos

import pyautogui
import time



#pyautogui.click - clica
#pyautogui.write - escreve um texto
#   #pyautogui.hotkey - aperta um atalho (hotkey)
pyautogui.PAUSE = 0.5 
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
# Passo a passo do seu programa
# Passo 1: Entrar no Sistema da empresa
# abriria o navegador
pyautogui.press("win")
pyautogui.write("Edge")
pyautogui.press("Enter")
time.sleep(2)

pyautogui.write(link)
pyautogui.press("Enter")
#fazer uma pausa maior pro site carregar
time.sleep(2)

# Passo 2: Fazer login
# clicar no campo de email

pyautogui.click(x=635, y=458)
pyautogui.write("joaopedrogfagundes@gmail.com")
time.sleep(0.5)

pyautogui.press("Tab") # passar para o proximo campo
pyautogui.write("2408")
pyautogui.press("Tab") #passar para o botão
pyautogui.press("Enter")

# fazer uma pausa maior pro site carregar
time.sleep(4)

# Passo 3: Abrir a base de Dados
# pip install pandas openpyxl
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:

# Passo 4: Cadastrar um produto
# código
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.click(x=621, y=317)
    pyautogui.write("MOLO000251")
    pyautogui.press("Tab")
    # Marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    
    # Tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    # preço
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    # custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    # obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab") #passar para o botão enviar
    pyautogui.press("enter") #cadastrar o produto
    pyautogui.scroll(5000) #rolar a tela para cima


# Passo 5: Repetir o passo 4 para cadastrar mais produtos
# nan = not a number





