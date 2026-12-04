# Entrada de vários valores - É possível receber valores na mesma linha ultilizando split()

nome, idade, cidade=input(
'Digite nome, idade e cidade separados por espaço: '
).split() # Armazena os valores digitados pelo usuário nas variáveis 'nome', 'idade' e 'cidade'

idade = int(idade) # Converte a idade de string para inteiro 

# exibe o nome, idade e cidade do usuário usando f-string para formatação da saída.
print(f'{nome} tem {idade} anos e mora em {cidade}.')

