numero = int(input("Digite um númemro inteiro: "))

contador = 0

while (numero>=contador): 
    resultado = numero - contador
    if (resultado == 0):
        print(f"Lançamento!")
        break
    print(resultado)
    contador += 1

