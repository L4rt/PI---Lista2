orcamento_maximo = float(input("Informe o orçamento maximo: "))
total_gasto = 0
while(total_gasto<=orcamento_maximo):
    gastos = float(input("Informe o valor a ser gasto: "))
    if gastos < 0:
        print("Encerrando programa...")
        break
    
    total_gasto += gastos
    
    if (total_gasto > orcamento_maximo):
        print("Orçamento excedido!")
        break
    
    if (total_gasto == orcamento_maximo):
        print(f"Limite orçamentário atingido.")
        break
    
saldo = orcamento_maximo - total_gasto

print("Total gasto:", total_gasto)
print("Saldo restante:", saldo)
    
    

    