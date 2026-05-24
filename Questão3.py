numero = int(input("Informe um número inteiro positivo: "))

contador = 1

while contador <= 10:
    resultado = numero * contador
    print(f"{numero} x {contador} = {resultado}")
    
    contador += 1