def main():
    
    def win_loss_calc(win, loss):
        balance = win - loss
        return balance

    def level_calc(win_loss_count):
        if win_loss_count <= 10:
            return "Ferro"
        elif 11 <= win_loss_count <= 20:
            return "Bronze"
        elif 21 <= win_loss_count <= 50:
            return "Prata"
        elif 51 <= win_loss_count <= 80:
            return "Ouro"
        elif 81 <= win_loss_count <= 90:
            return "Diamante"
        elif 91 <= win_loss_count <=100:
            return "Lendário"
        else:
            return "Imortal"

    win_count = int(input("Digite o número de VITÓRIAS do jogador: "))
    loss_count = int(input("Digite agora o número de DERROTAS do jogador: "))

    win_balance = win_loss_calc(win_count, loss_count)
    level = level_calc(win_balance)
    print(f"O Herói tem saldo de vitórias de {win_balance} e está no nível {level}.")

main()