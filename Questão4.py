idade = int(input("Digite uma idade entre 0 e 150: "))

while idade < 0 or idade > 150:
    print("Idade inválida!")
    idade = int(input("Digite novamente: "))

print("Idade válida:", idade)