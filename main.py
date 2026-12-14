# ==============================================================
#  SISTEMA COMPARATIVO DA PDAD 2024
#  Trabalho final de APC - UnB
#  Isabela Mundim Santiago/ dezembro 2026
#
#  o programa tem como objetivo comparar Regiões Administrativas (RAs) do DF em um
#  tema da PDAD 2024 e gerar um relatório em PDF com um gráfico.
# ==============================================================


# --------------------------------------------------------------
# PARTE 1 - BIBLIOTECAS
# --------------------------------------------------------------
from datetime import datetime
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt


# --------------------------------------------------------------
# PARTE 2 - LEITURA DOS DADOS DA PDAD
# --------------------------------------------------------------

print("Carregando os dados da PDAD 2024...")

moradores = pd.read_csv("dados/moradores.csv", sep=";", decimal=",",
                        encoding="utf-8-sig", low_memory=False)

domicilios = pd.read_csv("dados/domicilios.csv", sep=";", decimal=",",
                         encoding="utf-8-sig", low_memory=False)

print("Dados carregados!")


# --------------------------------------------------------------
# PARTE 3 - LISTAS DE TEMAS E DE RAs
# --------------------------------------------------------------

TEMAS = [
    "Renda per capita",
    "Moradores com plano de saúde",
    "Adultos com ensino superior completo",
    "Mais de 1 hora até o trabalho",
    "Domicílios ligados à rede de esgoto",
]

# As 10 RAs que o usuário pode escolher.

NOMES_RAS = [
    "Plano Piloto",
    "Águas Claras",
    "Sobradinho",
    "Taguatinga",
    "Ceilândia",
    "Guará",
    "Riacho Fundo",
    "Planaltina",
    "Lago Sul",
    "Lago Norte",
]

CODIGOS_RAS = [5301, 5320, 5305, 5303, 5309, 5310, 5317, 5306, 5316, 5318]


# --------------------------------------------------------------
# PARTE 4 - CÁLCULOS (uma função para cada tema)
# --------------------------------------------------------------
# PESO (coluna peso_mor ou peso_dom) -> cada entrevistado representa vários outros moradores ou dom.
# códigos 88888 e 99999 -> "não sabe" e "não se aplica"

def calcular_renda(codigo):
    # 1. pega só as casas dessa RA
    casas = domicilios[domicilios["localidade"] == codigo]

    # 2. tira as casas que não informaram a renda
    casas = casas[casas["renda_domiciliar_pc_r"] != 88888]
    casas = casas[casas["renda_domiciliar_pc_r"] != 99999]

    # 3. média ponderada: soma de (renda x peso) dividida pela soma dos pesos
    renda_vezes_peso = casas["renda_domiciliar_pc_r"] * casas["peso_dom"]
    soma_renda_vezes_peso = renda_vezes_peso.sum()
    soma_pesos = casas["peso_dom"].sum()
    media = soma_renda_vezes_peso / soma_pesos
    return media


def calcular_plano_de_saude(codigo):
    # 1. pega só as pessoas dessa RA
    pessoas = moradores[moradores["localidade"] == codigo]

    # 2. tira quem não respondeu
    pessoas = pessoas[pessoas["G05"] != 88888]

    # 3. separa quem tem plano de saúde (resposta 1)
    com_plano = pessoas[pessoas["G05"] == 1]

    # 4. porcentagem: peso de quem tem plano dividido pelo peso de todos
    porcentagem = com_plano["peso_mor"].sum() / pessoas["peso_mor"].sum() * 100
    return porcentagem


def calcular_ensino_superior(codigo):
    # 1. pega só as pessoas dessa RA
    pessoas = moradores[moradores["localidade"] == codigo]

    # 2. só adultos com 25 anos ou mais
    pessoas = pessoas[pessoas["idade_calculada"] >= 25]

    # 3. tira quem está sem classificação (código 8)
    pessoas = pessoas[pessoas["escolaridade"] != 8]

    # 4. separa quem tem ensino superior completo (código 7)
    com_superior = pessoas[pessoas["escolaridade"] == 7]

    # 5. porcentagem: peso de quem tem superior dividido pelo peso de todos
    porcentagem = com_superior["peso_mor"].sum() / pessoas["peso_mor"].sum() * 100
    return porcentagem


def calcular_tempo_trabalho(codigo):
    # 1. pega só as pessoas dessa RA
    pessoas = moradores[moradores["localidade"] == codigo]

    # 2. tira quem não trabalha (99999) e quem não respondeu (88888)
    pessoas = pessoas[pessoas["I10"] != 88888]
    pessoas = pessoas[pessoas["I10"] != 99999]

    # 3. separa quem leva mais de 1 hora (respostas 5, 6, 7, 8 e 9)
    mais_de_1_hora = pessoas[pessoas["I10"] >= 5]

    # 4. porcentagem: peso de quem leva mais de 1h dividido pelo peso de todos
    porcentagem = mais_de_1_hora["peso_mor"].sum() / pessoas["peso_mor"].sum() * 100
    return porcentagem


def calcular_esgoto(codigo):
    # 1. pega só as casas dessa RA
    casas = domicilios[domicilios["localidade"] == codigo]

    # 2. tira as casas que não responderam
    casas = casas[casas["B14"] != 88888]

    # 3. separa as casas ligadas à rede de esgoto (resposta 1)
    com_esgoto = casas[casas["B14"] == 1]

    # 4. porcentagem: peso das casas com esgoto dividido pelo peso de todas
    porcentagem = com_esgoto["peso_dom"].sum() / casas["peso_dom"].sum() * 100
    return porcentagem


def calcular(tema, codigo):
    # chama a função certa de acordo com o tema escolhido
    if tema == 1:
        return calcular_renda(codigo)
    elif tema == 2:
        return calcular_plano_de_saude(codigo)
    elif tema == 3:
        return calcular_ensino_superior(codigo)
    elif tema == 4:
        return calcular_tempo_trabalho(codigo)
    else:
        return calcular_esgoto(codigo)


def formatar(tema, valor):
    # renda aparece em reais; os outros temas aparecem em porcentagem
    if tema == 1:
        texto = "R$ " + str(int(valor))      # int() tira os centavos
    else:
        texto = str(round(valor, 1)) + "%"
    return texto


# --------------------------------------------------------------
# PARTE 5 - MENUS
# --------------------------------------------------------------

def ler_numero(pergunta, minimo, maximo):
    # repete a pergunta até a pessoa digitar um número válido
    while True:
        resposta = input(pergunta)
        if resposta.isdigit():
            numero = int(resposta)
            if numero >= minimo and numero <= maximo:
                return numero
        print("Valor inválido! Digite um número entre", minimo, "e", maximo)


def escolher_tema():
    print()
    print("--- TEMAS ---")
    for i in range(len(TEMAS)):
        print(i + 1, "-", TEMAS[i])

    tema = ler_numero("Escolha o tema: ", 1, len(TEMAS))
    print("Tema escolhido:", TEMAS[tema - 1])
    return tema


def escolher_ras():
    print()
    print("--- REGIÕES ADMINISTRATIVAS ---")
    for i in range(len(NOMES_RAS)):
        print(i + 1, "-", NOMES_RAS[i])

    # primeiro pergunta quantas RAs a pessoa quer (mínimo 2)
    quantidade = ler_numero("Quantas RAs você quer comparar? ", 2, len(NOMES_RAS))

    # depois pede uma RA de cada vez
    escolhidas = []   # aqui ficam as posições das RAs escolhidas
    while len(escolhidas) < quantidade:
        numero = ler_numero("Número da RA: ", 1, len(NOMES_RAS))
        posicao = numero - 1
        if posicao in escolhidas:
            print("Essa RA já foi escolhida. Escolha outra.")
        else:
            escolhidas.append(posicao)
            print("Adicionada:", NOMES_RAS[posicao])

    return escolhidas


# --------------------------------------------------------------
# PARTE 6 - RELATÓRIO EM PDF
# --------------------------------------------------------------

def gerar_relatorio(tema, escolhidas):
    nome_tema = TEMAS[tema - 1]

    # 1. calcula o valor de cada RA escolhida
    nomes = []
    valores = []
    print()
    print("Resultados:")
    for posicao in escolhidas:
        nome = NOMES_RAS[posicao]
        codigo = CODIGOS_RAS[posicao]
        valor = calcular(tema, codigo)
        nomes.append(nome)
        valores.append(valor)
        print(nome, "->", formatar(tema, valor))

    # 2. pega a data e a hora de agora
    agora = datetime.now()
    data_hora = agora.strftime("%d/%m/%Y %H:%M")
    data_arquivo = agora.strftime("%Y-%m-%d")

    # 3. gera o pdf em formato de folha A4
    plt.figure(figsize=(8.27, 11.69))

    # 4. cabeçalho (os números dizem a posição na página: 0 = embaixo, 1 = em cima)
    plt.figtext(0.5, 0.94, "Sistema Comparativo da PDAD 2024", ha="center", fontsize=18)
    plt.figtext(0.1, 0.90, "Autora: Isabela Mundim Santiago")
    plt.figtext(0.1, 0.88, "Desenvolvido em dezembro de 2026")
    plt.figtext(0.1, 0.86, "Data de execução: " + data_hora)

    # 5. gráfico de barras
    plt.bar(nomes, valores)
    plt.title(nome_tema)
    plt.xticks(rotation=45, ha="right")   # inclina os nomes das RAs para caber
    plt.ylim(0, max(valores) * 1.15)      # deixa um espaço em cima das barras

    # 6. escreve o valor em cima de cada barra
    for i in range(len(valores)):
        plt.text(i, valores[i], formatar(tema, valores[i]), ha="center", va="bottom",
                 fontsize=8)

    # 7. deixa espaço em cima para o cabeçalho e embaixo para a legenda
    plt.subplots_adjust(top=0.78, bottom=0.35)

    # 8. legenda embaixo do gráfico
    legenda = "Gráfico 1. " + nome_tema + ": comparação entre RAs do Distrito Federal."
    plt.figtext(0.5, 0.2, legenda, ha="center")

    # 9. monta o nome do arquivo: tema + RAs + data
    nome_arquivo = "relatorio_comparativo_" + nome_tema
    for nome in nomes:
        nome_arquivo = nome_arquivo + "_" + nome
    nome_arquivo = nome_arquivo + "_" + data_arquivo + ".pdf"
    nome_arquivo = nome_arquivo.replace(" ", "_")   # troca espaço por _
    nome_arquivo = nome_arquivo.lower()             # tudo em minúsculo

    # 10. salva o PDF na pasta atual
    plt.savefig(nome_arquivo)
    plt.close()
    print()
    print("Relatório gerado:", nome_arquivo)


# --------------------------------------------------------------
# PARTE 7 - MENU PRINCIPAL
# --------------------------------------------------------------
tema = 0           # 0 quer dizer que nenhum tema foi escolhido ainda
escolhidas = []    # lista vazia quer dizer que nenhuma RA foi escolhida ainda

while True:
    print()
    print("===== Sistema Comparativo da PDAD 2024 =====")
    print("1 - Selecionar tema")
    print("2 - Selecionar regiões administrativas")
    print("3 - Gerar relatório")
    print("0 - Sair")
    opcao = ler_numero("Opção: ", 0, 3)

    if opcao == 1:
        tema = escolher_tema()

    elif opcao == 2:
        escolhidas = escolher_ras()

    elif opcao == 3:
        if tema == 0:
            print("Escolha um tema primeiro (opção 1).")
        elif len(escolhidas) < 2:
            print("Escolha as RAs primeiro (opção 2).")
        else:
            gerar_relatorio(tema, escolhidas)

    else:
        print("Obrigada por usar o Sistema!! Até mais :)")
        break
