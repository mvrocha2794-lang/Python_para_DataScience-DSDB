# Exercício 10: Desempenho do Vendedor
vendedor = input("Nome do vendedor: ")
meta = float(input("Meta mensal (R$): "))
vendas = float(input("Valor total vendido (R$): "))

if meta <= 0 or vendas < 0:
    print("Erro: A meta deve ser maior que zero e as vendas não podem ser negativas!")
else:
    atingimento = (vendas / meta) * 100
    print(f"\nVendedor: {vendedor}")
    print(f"Atingimento da Meta: {atingimento:.2f}%")

    if atingimento < 80:
        print("Situação: Abaixo da meta")
    elif atingimento < 100:
        print("Situação: Próximo da meta")
    elif atingimento < 120:
        print("Situação: Meta atingida")
    else:
        print("Situação: Meta superada")