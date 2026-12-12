vendas_2022 = float(input("Digite o valor das vendas de 2022: "))
vendas_2023 = float(input("Digite o valor das vendas de 2023: "))

variacao = vendas_2023 - vendas_2022

variacao = ((vendas_2023 - vendas_2022) / vendas_2022) * 100

print(f"\nA variação percentual nas vendas foi de: {variacao:.2f}%")


if variacao > 20:
    print("Sugestão: Bonificação para o time de vendas.")
elif variacao >= 2:
    print("Sugestão: Pequena bonificação para o time de vendas.")
elif variacao >= -10:
    print("Sugestão: Planejamento de políticas de incentivo às vendas.")
else:
    print("Sugestão: Corte de gastos.")
                          