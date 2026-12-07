# Exercício 13: Controle de Acesso
usuario = input("Digite o nome de usuário: ").strip()
senha = input("Digite a senha: ").strip()

if usuario == "admin" and senha == "1234":
    print("\n🟢 Acesso permitido! Bem-vindo ao sistema.")
else:
    print("\n🔴 Acesso negado! Usuário ou senha incorretos.")