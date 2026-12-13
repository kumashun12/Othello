import player
import field
import AI


AI_LIST = [AI.random_ai, AI.greedy_algorithm_ai, AI.evaluation_sheet_ai,
           AI.one_step_ai, AI.two_step_ai, AI.one_step_evaluation_ai, AI.two_step_evaluation_ai,
           AI.minimax2_ai, AI.minimax3_ai, AI.minimax4_ai]

AI_NAMES = ["ランダム", "貪欲法", "評価表", 
            "1手先読み（石の数）", "2手先読み（石の数）", "1手先読み（位置）", "2手先読み（位置）",
            "minimax（深さ2）", "minimax（深さ3）", "minimax（深さ4）"
            ]
NUM = 100

def game_result(stage):
        black_result = field.black_count(stage)
        white_result = field.white_count(stage)
        if black_result > white_result:
            return field.BLACK
        elif black_result < white_result:
            return field.WHITE
        else:
            return field.EMPTY
        

def repeat(func1, func2, num):
    black_wins = 0
    white_wins = 0
    draw = 0

    for i in range(num):
        turn = field.BLACK
        board = field.create_board()
        while True:
            moves = field.legal_moves(board, turn)

            if not moves:
                if not field.legal_moves(board, -turn):
                    break

                turn *= -1
                continue

            if turn == field.BLACK:
                r, c = func1(board, turn)
            elif turn == field.WHITE:
                r, c = func2(board, turn)

            if player.piece(board, r, c, turn):
                turn *= -1

        winner = game_result(board)

        if (winner == field.BLACK):
            black_wins += 1 
        elif (winner == field.WHITE):
            white_wins += 1
        else:
            draw += 1
        

    black_win_rate = black_wins/num
    white_win_rate = white_wins/num
    draw_rate = draw/num
    return black_win_rate, white_win_rate, draw_rate

if __name__ == "__main__":
    print ("AI同士の勝率を計算します")
    print("対戦させるAIを2つ選んでください")

    print("先攻（黒）")
    print("1 ：ランダム           , 2：貪欲法             , 3：評価表")
    print("4 ：1手先読み（石の数）, 5：2手先読み（石の数）, 6：1手先読み（位置）")
    print("7 ：2手先読み（位置）  , 8：minimax（深さ2）   , 9：minimax（深さ3）")
    print("10：minimax（深さ4）")
    black_ai_mode = player.ask_number(1, 10)
    
    print("後攻（白）")
    print("1 ：ランダム           , 2：貪欲法             , 3：評価表")
    print("4 ：1手先読み（石の数）, 5：2手先読み（石の数）, 6：1手先読み（位置）")
    print("7 ：2手先読み（位置）  , 8：minimax（深さ2）   , 9：minimax（深さ3）")
    print("10：minimax（深さ4）")
    white_ai_mode = player.ask_number(1, 10)
    
    players = {field.BLACK: AI_LIST[black_ai_mode-1], field.WHITE: AI_LIST[white_ai_mode-1]}

    black_rate, white_rate, draw_rate = repeat(AI_LIST[black_ai_mode-1], AI_LIST[white_ai_mode-1], NUM)
    print(f" {AI_NAMES[black_ai_mode-1]}（黒）対 {AI_NAMES[white_ai_mode-1]}（白）：黒の勝率{black_rate:.0%}、白の勝率{white_rate:.0%}、引き分け{draw_rate:.0%}")



