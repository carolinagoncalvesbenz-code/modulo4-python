# 1. Classe aluno com atributos nome, numero e nota
class aluno:
    def __init__(self, nome, numero, nota):
        self.nome = nome
        self.numero = numero
        self.nota = nota

    def mostrar_dados(self):
        print(f"Nome: {self.nome} | Numero: {self.numero} | Nota: {self.nota}")


nome = input("Introduz o nome do aluno: ")
numero = int(input("Introduz o numero do aluno: "))
nota = float(input("Introduz a nota do aluno (0 a 20): "))

a1 = aluno(nome, numero, nota)
a1.mostrar_dados()

# 2. Classe Base para calcular a area de um retangulo
class Base:
    def __init__(self, comprimento, largura):
        self.comprimento = comprimento
        self.largura = largura

    def calcular_area(self):
        return self.comprimento * self.largura


comprimento = float(input("Introduz o comprimento do retangulo: "))
largura = float(input("Introduz a largura do retangulo: "))

retangulo = Base(comprimento, largura)
print(f"Area do retangulo: {retangulo.calcular_area():.2f}")

input("Pulsa Enter para salir...")
