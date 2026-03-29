import random

elementos = "1234567890"
tamanho = int(input("digite o comprimento da senha desejada"))


senha = ""

for i in range(tamanho):
    caractere = random.choice(elementos)

    senha += caractere

print(f"a senha gerada é: {senha}")