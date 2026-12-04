# Solicita ao usuario que digite a quantidade de máquinas a serem analisadas e converte a entrada para um número inteiro
quantidade = int(input('Quantas máquinas desejo analisar'))
soma = 0 # Inicializa a variável 'soma' com o valor 0 para armazenar a soma das temperaturas
alertas = 0 # Inicializa a variável 'alertas' com o valor 0 para contar a quantidade de alertas de temperatura elevada
# Loop que intera de 0 até a quantidade de máquinas digitada pelo usuário
for i in range (quantidade):
    temperatura = float
input(f'temperatuda da maquina {i + 1 }: ')# Solicita ao usuário que digite a temperatura da máquina e converte a entrada para float
)

soma += temperatura # Adiciona a temperatura digitada à variável 'soma' para calcular a soma total das temperaturas

if temperatura > 80: # Verifica se a temperatura digitada é maior que 80 
    alertas += 1 # Incrementa a variável 'alertas' em 1 para contar a quantidade de alertas de temperaturas elevadas
    print('ALERTA: temperatura elevada!') #Exibe a mensagem de alerta se a temperatura digitada for maior que 80 
else:     