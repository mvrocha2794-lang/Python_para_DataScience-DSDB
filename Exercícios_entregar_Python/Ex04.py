produto1 = float(input("Digite o preço do primeiro produto: "))
produto2 = float(input("Digite o preço do segundo produto: "))
produto3 = float(input("Digite o preço do terceiro produto: "))

if  produto1 <= produto2 and produto1 <= produto3:
    print(f"comprar o produto 1 {produto1}")

elif produto2 <= produto1 and produto2 <= produto3:
    print(f"comprar o produto 2 {produto2}")

else:
    print(f"comprar o produto 3 {produto3}")