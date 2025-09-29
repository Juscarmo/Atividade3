# Solicita a idade do usuário
try:
    idade = int(input("Por favor, digite sua idade: "))

    # Verifica se a idade é um número positivo
    if idade < 0:
        print("Idade inválida. Por favor, digite um número positivo.")
    
    # Classifica a idade em uma das categorias
    elif idade <= 12:
        print("Você é uma Criança.")
    elif idade <= 17:
        print("Você é um Adolescente.")
    elif idade <= 59:
        print("Você é um Adulto.")
    else:  # Para idades a partir de 60
        print("Você é um Idoso.")

except ValueError:
    print("Entrada inválida. Por favor, digite um número inteiro para a idade.")