# Empacotamento e desempacotamento de dicionários
# a, b = 1, 2
# a, b = b, a
# # print(a, b)


# (a1, a2), (b1, b2) = pessoa.items()
# print(a1, a2)
# print(b1, b2)

# for chave, valor in pessoa.items():
#     print(chave, valor)

# pessoa = {
#     'nome': 'Aline',
#     'sobrenome': 'Souza',
# }

# dados_pessoa = {
#     'idade': 16,
#     'altura': 1.6,
# }

# pessoas_completa = {**pessoa, **dados_pessoa}
# print(pessoas_completa)

# args e kwargs
# args (já vimos)
# kwargs - keyword arguments (argumentos nomeados)


# def mostro_argumentos_nomeados(*args, **kwargs):
#     print('NÃO NOMEADOS:', args)

#     for chave, valor in kwargs.items():
#         print(chave, valor)


# # mostro_argumentos_nomeados(nome='Joana', qlq=123)
# # mostro_argumentos_nomeados(**pessoas_completa)

# configuracoes = {
#     'arg1': 1,
#     'arg2': 2,
#     'arg3': 3,
#     'arg4': 4,
# }
# mostro_argumentos_nomeados(**configuracoes)

# for arg1, arg2 in dados_pessoa.items():
#     print(arg1, arg2)

# operacoes_validas = {"+", "-", "*", "/"}

# operacao = input("Digite a operação desejada (+, -, * ou /): ").strip()


# if operacao not in operacoes_validas:
#     print("Operação inválida.")
#     exit()

# numero1 = int(input("Digite o primeiro número: "))
# numero2 = int(input("Digite o segundo número: "))

# if operacao == "+":
#     resultado = numero1 + numero2
# elif operacao == "-":
#     resultado = numero1 - numero2
# elif operacao == "*":
#     resultado = numero1 * numero2
# elif operacao == "/":
#     if numero2 == 0:
#         print("Não é possível dividir por zero.")
#         resultado = None
#     else:
#         resultado = numero1 / numero2

# if "resultado" in locals() and resultado is not None:
#     print(f"O resultado de {numero1} {operacao} {numero2} é: {resultado}")

palavra_secreta = "python"
letras_acertadas = []
tentativas = 6

print("Jogo de adivinhar a palavra!")

while tentativas > 0:
    palavra_mostrada = ""

    for letra in palavra_secreta:
        if letra in letras_acertadas:
            palavra_mostrada += letra
        else:
            palavra_mostrada += "_"

    print("\nPalavra:", palavra_mostrada)
    print("Tentativas restantes:", tentativas)

    if "_" not in palavra_mostrada:
        print("Parabéns! Você acertou a palavra.")
        break

    palpite = input("Digite uma letra: ").lower().strip()

    if len(palpite) != 1 or not palpite.isalpha():
        print("Digite apenas uma letra.")
        continue

    if palpite in letras_acertadas:
        print("Você já tentou essa letra.")
        continue

    letras_acertadas.append(palpite)

    if palpite not in palavra_secreta:
        tentativas -= 1
        print("Letra incorreta!")

if tentativas == 0:
    print(f"\nVocê perdeu. A palavra era: {palavra_secreta}")


