# Solicita o peso e a altura do usuário
try:
    peso = float(input("digite seu peso em kg (ex: 70.5): "))
    altura = float(input("digite sua altura em metros (ex: 1.75): "))

    # Garante que os valores inseridos sejam positivos
    if peso <= 0 or altura <= 0:
        print("Valores inválidos. O peso e a altura devem ser maiores que zero.")
    else:
        # Calcula o IMC
        imc = peso / (altura ** 2)

        # Classifica o resultado do IMC de acordo com a tabela
        if imc < 18.5:
            classificacao = "Abaixo do peso"
        elif imc < 25:
            classificacao = "Peso normal"
        elif imc < 30:
            classificacao = "Sobrepeso"
        else:
            classificacao = "Obeso"

        # Exibe o resultado para o usuário
        print(f"\nSeu IMC é: {imc:.2f}")
        print(f"Classificação: {classificacao}")

except ValueError:
    print("Entrada inválida, digite apenas números.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")