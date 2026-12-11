# Exercícios
# Crie funções que duplicam, triplicam e quadruplicam
# o número recebido como parâmetro.
# def duplicar(numero):
#     return numero * 2


# def triplicar(numero):
#     return numero * 3


# def quadruplicar(numero):
#     return numero * 4
def criar_multiplicador(multiplicador):
    def multiplicar(numero):
        return numero * multiplicador
    return multiplicar


duplicar = criar_multiplicador(2)
triplicar = criar_multiplicador(3)
quadruplicar = criar_multiplicador(4)


print(list(map(duplicar, (2, 3, 4, 5))))      # [4, 6, 8, 10]
print(list(map(triplicar, (2, 3, 4, 5))))     # [6, 9, 12, 15]
print(list(map(quadruplicar, (2, 3, 4, 5))))   # [8, 12, 16, 20]