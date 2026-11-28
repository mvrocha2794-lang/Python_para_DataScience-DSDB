while True: # Loop infinito que continua até que a senha seja digitada 
    senha = input('Digite a senha: ') # Solicita ao usuário que digita a senha e armazena na variável 'senha'

    if senha == '1234': # Verifica se a senha digitada é igual a '1234'
            print('Acesso permitido!') # Exibe mensagem de acesso permitido se a senha estiver correta
            break # Encerra o loop se a senha estiver correta

    else:    
            print('Senha incorreta') # Exibe mensagem de senha incorreta se a senha digitada não for igual a '1234'
