
from game_state import create_board, print_board, make_move, is_terminal, check_winner, get_possible_moves
from benchmark import measure
from visualize import print_move_table, print_summary_table, plot_graphs


def get_human_move(board):
    while True:
        try:
            move = input("Hamlen (satır,sütun): ")
            row, col = map(int, move.split(","))
            if (row, col) in get_possible_moves(board):
                return (row, col)
            print("Geçersiz hamle! Tekrar dene.")
        except ValueError:
            print("Hatalı format! Örnek: 1,1")


def play_game(mode):
    board = create_board()
    results = []
    
    # Mod 2 için derinlik al
    if mode == 2:
        while True:
            try:
                fixed_depth = int(input("Derinlik (1-9): "))
                if 1 <= fixed_depth <= 9:
                    break
                print("1-9 arası bir değer gir.")
            except ValueError:
                print("Geçersiz değer!")
    
    print("\nOyun başlıyor!")
    print("Sen: O, Bilgisayar: X")
    print_board(board)
    
    current_player = "X"  # X başlar
    
    while not is_terminal(board):
        if current_player == "X":
            # Bilgisayar oynuyor
            print("Bilgisayar düşünüyor...")
            
            # Derinlik belirle
            if mode == 1:
                depth = len(get_possible_moves(board))
            else:
                depth = fixed_depth
            
            # Ölçüm yap
            result = measure(board, depth)
            results.append(result)
            
            # Ara tablo bastır
            print_move_table(result)
            
            # Hamle yap
            best_move = result['best_move']
            board = make_move(board, best_move, "X")
            print(f"\nBilgisayar hamle yaptı: {best_move}")
        
        else:
            # İnsan oynuyor
            print("Senin sıran (O).")
            move = get_human_move(board)
            board = make_move(board, move, "O")
        
        print_board(board)
        current_player = "O" if current_player == "X" else "X"
    
    # Oyun bitti
    winner = check_winner(board)
    if winner == "X":
        print("Bilgisayar kazandı!")
    elif winner == "O":
        print("Tebrikler, kazandın!")
    else:
        print("Berabere!")
    
    # Sonuçları göster
    if results:
         print_summary_table(results)
         if mode == 1:  # Sadece mod 1'de grafik
            plot_graphs(results)


def main():

    print("=" * 50)
    print("TIC-TAC-TOE: Minimax vs Alfa-Beta Karşılaştırması")
    print("=" * 50)
    print("\nMod seç:")
    print("1. Karşılaştırmalı (otomatik derinlik)")
    print("2. Manuel (derinlik seç)")
    
    while True:
        try:
            mode = int(input("\nSeçim (1-2): "))
            if mode in [1, 2]:
                break
            print("1 veya 2 gir.")
        except ValueError:
            print("Geçersiz değer!")
    
    play_game(mode)


if __name__ == "__main__":
    main()