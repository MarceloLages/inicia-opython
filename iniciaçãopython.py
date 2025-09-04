def dividir_figurinhas():
    total_de_figurinhas = int(input("Digite o total de figurinhas: "))
    numero_de_amigos = int(input("Digite o número de amigos: "))
    figurinhas_amigo = total_de_figurinhas // (numero_de_amigos + 2)
    figurinhas_joao = 2 * figurinhas_amigo
    print(f"João recebeu {figurinhas_joao} figurinhas")

def excursao():
    numero_de_alunos = int(input("Digite a quantidade de alunos: "))
    numero_de_monitores = int(input("Digite a quantidade de monitores: "))

    if numero_de_alunos + numero_de_monitores <= 50:
        print("Sim, pode ir")
    else:
        print("Não pode ir")


def idade_filhos():
    idade_monica = 40
    idade_filho1 = 12
    idade_filho2 = 15
    idade_filho3 = idade_monica - (idade_filho1 + idade_filho2)
    idades = [idade_filho1, idade_filho2, idade_filho3]
    mais_velho = max(idades)
    print(f"O filho mais velho tem {mais_velho} anos.")

def calcula_idade_maior(idade_monica, idade_filho1, idade_filho2):
    idade_filho3 = idade_monica - idade_filho1 - idade_filho2
    idade_maxima = max(idade_filho1, idade_filho2, idade_filho3)
    return idade_maxima


def tabuada(numero):
    for contador in range(1, 11):  # Gera números de 1 a 10
        print(f"{numero} x {contador} = {numero * contador}")


def calcula_tabuada():
    numero = int(input("Digite o número da tabuada que deseja ver: "))
    print(f"Tabuada do {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")





