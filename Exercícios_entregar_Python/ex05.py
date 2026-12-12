# 1. Leitura das entradas
tipo = input("Digite o tipo de combustível (E - Etanol, G - Gasolina): ").upper()
litros = float(input("Digite a quantidade de litros: "))


if tipo == "E":
    preco_base = 3.45
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05
elif tipo == "G":
    preco_base = 5.50
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06
else:
    preco_base = 0
    print("Tipo de combustível inválido!")

# 3. Cálculo do valor a pagar (se o tipo for válido)
if preco_base > 0:
    valor_total = litros * preco_base * (1 - desconto)
    print(f"\nCombustível selecionado: {tipo}")
    print(f"Litros abastecidos: {litros:.2f} L")
    print(f"Valor total a pagar com desconto: R$ {valor_total:.2f}")
