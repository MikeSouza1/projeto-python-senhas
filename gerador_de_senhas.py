import random
import string

letras_maisculas = string.ascii_uppercase
letras_minusculas = string.ascii_lowercase
numeros = string.digits
caracteres_especiais = string.punctuation

# perguntar ao usuário o tamanho da senha e validar a entrada

while True:
    try:
        # perguntar o tamanho desejado para a senha
        tamanho = int(input("Digite o tamanho da senha desejada: "))
        # validar se o tamanho é um valor positivo ou não
        if tamanho <= 0:
            print("O tamanho da senha deve ser um número positivo. Tente novamente.")
            continue
        else:
            break
    except ValueError:
        # mensagem de aviso para entrada inválida
        print("Entrada inválida. Por favor, insira um número inteiro.")

# fim da validação ----------------
# perguntar ao usuário quais tipos de caracteres incluir na senha
# validar a entrada para garantir que seja 's' ou 'n'

while True:
    error_message = "Entrada inválida. Por favor, responda com 's' ou 'n'."
    try:
        incluir_maiusculas = input("Incluir letras maiúsculas? (s/n): ").lower()
        if incluir_maiusculas not in ['s', 'n']:
            print(error_message)
            continue
        incluir_minusculas = input("Incluir letras minúsculas? (s/n): ").lower()
        if incluir_minusculas not in ['s', 'n']:
            print(error_message)
            continue
        incluir_numeros = input("Incluir números? (s/n): ").lower()
        if incluir_numeros not in ['s', 'n']:
            print(error_message)
            continue
        incluir_especiais = input("Incluir caracteres especiais? (s/n): ").lower()
        if incluir_especiais not in ['s', 'n']:
            print(error_message)
            continue
        else:
            break
    except ValueError:
        print(error_message)

# construir o conjunto de caracteres a serem usados

caracteres = ''

if incluir_maiusculas:
    caracteres += letras_maisculas
if incluir_minusculas:
    caracteres += letras_minusculas
if incluir_numeros:
    caracteres += numeros
if incluir_especiais:
    caracteres += caracteres_especiais

# gerando e exibindo a senha

senha = ''.join(random.choice(caracteres) for x in range(tamanho))
print(f"Sua senha gerada é: {senha}")
