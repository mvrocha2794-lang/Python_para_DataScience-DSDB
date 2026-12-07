# Exercício 11: Monitoramento de Temperatura
maquina = input("Nome da máquina: ")
temp = float(input("Temperatura atual (°C): "))

print(f"\nMáquina: {maquina}")

if temp < 40:
    print("Estado: Operação normal")
elif temp < 60:
    print("Estado: Atenção")
elif temp <= 80:
    print("Estado: Alerta de aquecimento")
else:
    print("Estado: Temperatura crítica")
    print("ALERTA: verificar imediatamente a máquina!")