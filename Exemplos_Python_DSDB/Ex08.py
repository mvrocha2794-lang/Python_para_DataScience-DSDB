# Exemplo 02 - Desempacotando uma tupla
produto = (101, 'Notebook', 3500.00) # Cria a tupla em três variáveis: codigo, nome e preço

codigo, nome, preco = produto # Desempacota a tupla em três variáveis: codigo, nome e preço

print(f'Código: {codigo}') # Exibe o valor da varável codigo no terminal
print(f'Produto: {nome}') # Exibe o valor da variável nome no terminal
print(f'Preço: {preco:.2f}') # Exibe o valor da variável preço no terminal com duas casas decimais
