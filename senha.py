def validar_senha(senha:str)->bool:
    """Verifica se uma senha cumpre os requisitos mínimos de comprimento e caracteres """

    tamanho_minino =len(senha)>=8

    maiuscula = any(char.isupper() for char in senha)

    numero = any(char.isdigit() for char in senha)

    return tamanho_minino and maiuscula and numero

print("Senha", validar_senha("Senha123"))

print("Senha", validar_senha("senhaalterada"))

print("Senha", validar_senha("minhasenha3333"))