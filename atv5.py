nome = input("\ndigite seu nome para cadastrar:")
with open("usuario.txt", "a") as arquivo:
    arquivo.write(nome+"\n")
print(f"usuario {nome}")
print("cadastrado com um belo sucesso!")