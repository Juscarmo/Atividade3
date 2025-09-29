def verificar_ano_bissexto(ano):
    """
    Verifica se um ano é bissexto de acordo com as regras do calendário gregoriano.
    """
    # Um ano é bissexto se for divisível por 4, exceto...
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        return True
    else:
        return False

# --- Programa principal ---

try:
    ano_usuario = int(input("Digite um ano para verificar se é bissexto: "))

    # Verifica se o ano é válido (não negativo)
    if ano_usuario < 0:
        print("Ano inválido, digite um número positivo.")
    else:
        if verificar_ano_bissexto(ano_usuario):
            print(f"O ano {ano_usuario} É um ano bissexto.")
        else:
            print(f"O ano {ano_usuario} NÃO é um ano bissexto.")

except ValueError:
    print("Entrada inválida, digite um número inteiro.")