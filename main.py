numero_pensado = 59
tentativas = 0


while tentativas < 3:
    palpite = int(input("Digite o numero que estou pensando: "))
    tentativas += 1
    if palpite < numero_pensado:
        print("meu numero é maior")
    elif palpite > numero_pensado:
        print("Meu numero é menor")
    else:
        print("Parabens você ganhou")
        break
else:
    print("voce perdeu!!")



