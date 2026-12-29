# 1. Validar numero inteiro entre 0 e 120
try:
    numero = int(input("Introduz um numero inteiro (0 a 120): "))
    if 0 <= numero <= 120:
        print(f"Numero valido: {numero}")
    else:
        print("Erro: o numero deve estar entre 0 e 120.")
except ValueError:
    print("Erro: deve introduzir um numero inteiro valido.")

# 2. Divisao de dois numeros inteiros com tratamento de erros
try:
    n1 = int(input("Introduz o dividendo (inteiro): "))
    n2 = int(input("Introduz o divisor (inteiro): "))
    resultado = n1 / n2
    print(f"Resultado da divisao: {resultado:.2f}")
except ZeroDivisionError:
    print("Erro: nao e possivel dividir por zero.")
except ValueError:
    print("Erro: deve introduzir numeros inteiros validos.")

input("Pulsa Enter para salir...")
