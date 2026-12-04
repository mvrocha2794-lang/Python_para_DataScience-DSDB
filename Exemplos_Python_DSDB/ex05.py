# Ex listas verificando o valor máximo e minimo
# Cria a lista vendas
vendas = [150, 280, 350,120,500]

# calculando o total da soma dos elementos da lista 
total = sum(vendas)
quantidade = len(vendas) # calcula a quantidade de elementos da lista 
media = total /quantidade # calcula a media
maior = max(vendas) # pega o maior valor
menor = min(vendas) # pega o menor valor da lista
print(f'total: R$ {total:2f}') # Exibe o total de vendas com duas 
print(f'Quantidade: {quantidade}') # Exibe a quantidade de elemento
print(f'Média: {media:.2f}')
print(f'Maior venda: R$ {maior:.2f}')
print(f'Menor venda: R$ {menor:.2f'}')
vendas.append(300)
print(vendas)
print(len(vendas))

      