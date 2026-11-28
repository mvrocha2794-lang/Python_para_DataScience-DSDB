# Exemplo 06 cadastrando vendas e verificando se atingiria a meta
# cria uma lista vazia
vendas =[]

# preciso pegar 5 valores para preencher minha lista
for i in range(5):
    valor = float (input('digite o valor de venda:'))
    vendas.append(valor) # adiciona o valor digitado pelo usuario
print('Vendas cadastradas: ', vendas) # Exibe as vendas cadastradas 

# Verificando quais valores da lista são maiores do que 300
for valor in vendas: 
    if valor >=300: # verifica se o valor é maior ou igual a 300
         print(f'Venda acima da meta: R$ {valor:.2f}')
    else: # caso contrário
         print(f'Venda abaixo da meta: R$ {valor:.2f}')
            
