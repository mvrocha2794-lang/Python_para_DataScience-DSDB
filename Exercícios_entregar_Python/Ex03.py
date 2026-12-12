# Preço dos 3 anos
preco1 = float(input("Digite o preço do carro no primeiro ano: "))
preco2 = float(input("Digite o preço do carro no segundo ano: "))
preco3 = float(input("Digite o preço do carro no terceiro ano: "))

if preco1 > preco2 and preco1 > preco3:
    maiorpreco = preco1

elif preco2 >= preco3:
    maiorpreco = preco2

else:
    maior = preco3

if preco1 <= preco2 and preco1 <= preco3:
    menor = preco1
elif preco2 <= preco3:
    menor = preco2
else:
    menor = preco3

print(f"\nO valor mais ALTO foi: R$ {maior:.2f}")
print(f"O valor mais BAIXO foi: R$ {menor:.2f}")