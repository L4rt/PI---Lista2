escolha = 0
while(escolha!=3):
    
    print("MENU")
    print("1 - Somar dois números")
    print("2 - Subtrair dois números")
    print("3 - Sair")
    
    escolha = int(input("Número escolhido: "))
    
    if escolha == 1:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        
        soma = num1 + num2
        
        print("Resultado da soma:", soma)
    
    elif escolha == 2:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        
        subtracao = num1 - num2
        
        print("Resultado da subtração:", subtracao)
    
    elif escolha == 3:
        print("Programa encerrado.")
    
    else:
        print("Opção inválida!")