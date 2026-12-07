# Exercício 12: Monitoramento de Temperatura e Vibração
temp = float(input("Digite a temperatura (°C): "))
vibracao = float(input("Digite a vibração (mm/s): "))

if temp > 80 or vibracao > 15:
    print("\n ALERTA: Condições de operação fora do limite de segurança!")
    if temp > 80:
        print(f"- Temperatura elevada: {temp}°C (Limite: 80°C)")
    if vibracao > 15:
        print(f"- Vibração excessiva: {vibracao} mm/s (Limite: 15 mm/s)")
else:
    print("\n Máquina operando dentro dos parâmetros normais.")