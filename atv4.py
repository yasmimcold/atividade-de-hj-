try:
    with open("jogos.txt", "r") as arquivo:
     arquivo.read()
    
except:
    with open("jogos.txt", "w") as arquivo:
        arquivo.write('arquivo criado')
        print('arquivo nao existia agora foi criado')