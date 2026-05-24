horas = int(input("Quantas horas serão registradas? "))

contador = 1
producao_total = 0

while contador <= horas:
    producao = int(input(f"Digite a produção da {contador}ª hora: "))
    
    producao_total += producao
    contador += 1

media = producao_total / horas

print("Produção total:", producao_total)
print("Produção média por hora:", media)