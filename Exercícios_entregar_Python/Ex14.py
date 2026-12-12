# Exercício 14: Desconto Especial / VIP
valor_compra = float(input("Valor da compra (R$): "))
e_vip = input("O cliente é VIP? (S/N): ").strip().upper()

if valor_compra > 500 or e_vip == 'S':
    desconto = valor_compra * 0.10
    valor_final = valor_compra - desconto
    print(f"\n🎉 Parabéns! Você ganhou 10% de desconto (R$ {desconto:.2f}).")
    print(f"Valor final a pagar: R$ {valor_final:.2f}")
else:
    print(f"\nValor final a pagar: R$ {valor_compra:.2f} (sem desconto aplicável).")