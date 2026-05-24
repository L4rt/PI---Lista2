inicio = int(input("Informe o primeiro número inteiro: "))
fim = int(input("Informe o segundo número inteiro: "))

contador = inicio
while (contador<=fim):
    if (contador%2 == 0):
        print(contador)
    
    contador +=1