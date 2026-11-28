5
# Inicializa a variavel soma com o valor 0 
soma = 0 

for i in range(5):
    temperatura = float(input(f'temperatura {i+1}: '))
    soma += temperatura

  #soma = soma + temperatura
  # calcula a media das temperaturas
media = soma/5

print(f'temperatura media: {media:.2f} °C')