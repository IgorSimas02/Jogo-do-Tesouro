import random

def exibir_tabuleiro(tabuleiro):
    print("Tabuleiro")
    for linha in tabuleiro:
        print(" ".join(linha))
    print()

def obter_entrada(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if 0 <= valor <= 4:
                return valor
            else:
                print("Valor fora do intervalo! Digite um número entre 0 e 4.")
        except ValueError:
            print("Entrada inválida! Digite um número inteiro entre 0 e 4.")

def fornecer_dica(linha, coluna, tesouro_linha, tesouro_coluna):
    dicas = []
    if linha < tesouro_linha:
        dicas.append("mais para baixo")
    elif linha > tesouro_linha:
        dicas.append("mais para cima")

    if coluna < tesouro_coluna:
        dicas.append("mais para a direita")
    elif coluna > tesouro_coluna:
        dicas.append("mais para a esquerda")

    if dicas:
        print('Dica: ')
        print("O tesouro está " + " e ".join(dicas) + ".")
    else:
        print("Parabéns! Você encontrou o tesouro!")

def jogo_caca_ao_tesouro():
    tabuleiro = [["~" for _ in range(5)] for _ in range(5)]
    tesouro_linha = random.randint(0, 4)
    tesouro_coluna = random.randint(0, 4)
    tentativas = 7
    exibir_tabuleiro(tabuleiro)

    for tentativa in range(1, tentativas + 1):
        print(f"Tentativa {tentativa} de {tentativas}")

        linha = obter_entrada("Escolha a linha (0-4): ")
        coluna = obter_entrada("Escolha a coluna (0-4): ")

        if linha == tesouro_linha and coluna == tesouro_coluna:
            tabuleiro[linha][coluna] = "T"
            exibir_tabuleiro(tabuleiro)
            print("Você encontrou o tesouro! Parabéns!")
            return

        if tabuleiro[linha][coluna] == "X":
            print("Você já tentou essa posição. Tente outra.")
        else:
            tabuleiro[linha][coluna] = "X"
            fornecer_dica(linha, coluna, tesouro_linha, tesouro_coluna)
        exibir_tabuleiro(tabuleiro)

    print("Fim de jogo! Você não encontrou o tesouro.")
    print(f"O tesouro estava na posição: linha {tesouro_linha}, coluna {tesouro_coluna}")
    tabuleiro[tesouro_linha][tesouro_coluna] = "T"
    exibir_tabuleiro(tabuleiro)

if __name__ == "__main__":
    jogo_caca_ao_tesouro()