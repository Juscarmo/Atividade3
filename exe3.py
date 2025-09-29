
UNIDADES = {
    'C': 'Celsius',
    'F': 'Fahrenheit',
    'K': 'Kelvin'
}

def converter_temperatura(valor, unidade_origem, unidade_destino):
    """
    Converte uma temperatura de uma unidade para outra.
    """
    
    # 1. Converte a temperatura de origem para Celsius (base)
    if unidade_origem.upper() == 'F':
        celsius = (valor - 32) * 5/9
    elif unidade_origem.upper() == 'K':
        celsius = valor - 273.15
    else: # Unidade de origem já é Celsius
        celsius = valor

    # 2. Converte a temperatura base (Celsius) para a unidade de destino
    if unidade_destino.upper() == 'F':
        resultado = (celsius * 9/5) + 32
    elif unidade_destino.upper() == 'K':
        resultado = celsius + 273.15
    else: # Unidade de destino já é Celsius
        resultado = celsius
    
    return resultado

# --- Programa principal ---

try:
    # Solicita a entrada do usuário
    temperatura = float(input("Digite a temperatura: "))
    origem = input("Unidade de origem (C, F, K): ").strip().upper()
    destino = input("Unidade de destino (C, F, K): ").strip().upper()

    # Valida as unidades de entrada
    if origem not in UNIDADES or destino not in UNIDADES:
        print("Unidade(s) inválida(s), use 'C', 'F' ou 'K'.")
    elif origem == destino:
        print("A unidade de origem e de destino são as mesmas. O valor é:", temperatura)
    else:
        # Realiza a conversão
        resultado_final = converter_temperatura(temperatura, origem, destino)
        
        # Exibe o resultado formatado
        print(f"\n{temperatura:.2f}°{origem} é igual a {resultado_final:.2f}°{destino}")

except ValueError:
    print("Entrada inválida, digite um número para a temperatura.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")