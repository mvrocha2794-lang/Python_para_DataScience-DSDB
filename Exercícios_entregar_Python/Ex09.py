# Exercício 09: Nível de Consumo Energético
maquina = input("Nome da máquina: ")
potencia_kw = float(input("Potência (kW): "))
horas = float(input("Horas de funcionamento: "))

consumo_kwh = potencia_kw * horas

print(f"\nMáquina: {maquina}")
print(f"Consumo Total: {consumo_kwh:.2f} kWh")

if consumo_kwh < 100:
    print("Classificação: Baixo consumo")
elif consumo_kwh < 300:
    print("Classificação: Consumo moderado")
else:
    print("Classificação: Alto consumo")