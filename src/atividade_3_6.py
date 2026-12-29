# 1. Funcoes de saudacao consoante a hora do dia
def bom_dia():
    print("Bom dia")

def boa_tarde():
    print("Boa tarde")

def boa_noite():
    print("Boa noite")

while True:
    hora = int(input("Introduz a hora do dia (0 a 23): "))
    if 0 <= hora <= 23:
        break
    print("Hora invalida. Introduz um valor entre 0 e 23.")

if 6 <= hora <= 12:
    bom_dia()
elif 13 <= hora <= 19:
    boa_tarde()
else:
    boa_noite()

# 2. Funcao que devolve o maior de dois numeros ou indica igualdade
def maior(n1, n2):
    if n1 > n2:
        return f"O maior numero e: {n1}"
    elif n2 > n1:
        return f"O maior numero e: {n2}"
    else:
        return "Os numeros sao iguais."

a = int(input("Introduz o primeiro numero: "))
b = int(input("Introduz o segundo numero: "))
print(maior(a, b))

# 3. Funcao que mostra a tabuada de 1 a 10
def tabuada(numero):
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

num_tab = int(input("Introduz um numero para a tabuada: "))
tabuada(num_tab)

input("Pulsa Enter para salir...")
