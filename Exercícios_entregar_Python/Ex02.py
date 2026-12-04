# Porcentagem de crescimento
porcentagem = float(input("Digite a porcentagem de crescimento: "))
if porcentagem > 0: 
    print(f"Houve um crescimento de {porcentagem}% na produção.")
elif porcentagem < 0:
    print(f"Houve uma queda de {porcentagem}% na produção.")
else:
    print ("A produção permanceu estável. (0%)")