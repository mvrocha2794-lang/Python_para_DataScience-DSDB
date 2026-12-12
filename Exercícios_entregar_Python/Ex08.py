# Exercício 08: Tabela de Descontos
cliente = input("Nome do cliente: ")
valor_compra = float(input("Valor total da compra (R$): "))

if valor_compra < 100:
    desconto_pct = 0
elif valor_compra < 500:
    desconto_pct = 5
elif valor_compra < 1000:
    desconto_pct = 10
else:
    desconto_pct = 15

valor_desconto = valor_compra * (desconto_pct / 100)
valor_final = valor_compra - valor_desconto

print(f"\nCliente: {cliente}")
print(f"Desconto aplicado: {desconto_pct}% (R$ {valor_desconto:.2f})")
print(f"Valor final a pagar: R$ {valor_final:.2f}")