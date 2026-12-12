# Exercício 15: Monitoramento de Climatização Industrial
temp = float(input("Temperatura do ambiente (°C): "))
umidade = float(input("Umidade relativa do ar (%): "))

if temp > 35 and umidade < 30:
    print("\n ALERTA AMBIENTAL: Risco de superaquecimento e ar seco!")
    print("Ação recomendada: Ligar sistema de refrigeração e umidificação.")
else:
    print("\n Condições ambientais adequadas.")
