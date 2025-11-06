"""
じゃんけんゲームアプリ
→条件分岐と関数の練習
"""
# randomモジュールをインポート
import random

# 手のリスト(0:グー, 1:チョキ, 2:パー)
# インデックス(展示)がそのまま数値に対応する: 0=グー, 1=チョキ, 2=パー
hands = ["グー", "チョキ", "パー"]

"""
勝敗判定関数
"""
# (user, computer)は仮引数と言われ、のちに来るjyanken_jadge(user_hand, computer_hand)が実引数となる。順番通りの変数が対応している。
def jyanken_jadge(user, computer):
    # あいこ判定
    if user == computer:
        # 2つの手が同じなら「あいこ」
        return "draw" # あいこの場合、"draw"という文字列を返す

    # プレーヤー勝ち判定 (orを使って3パターンをまとめる)
    elif (user_hand == 0 and computer_hand == 1) or \
        (user_hand == 1 and computer_hand == 2) or \
        (user_hand == 2 and computer_hand == 0):
        return "win"

    # 上記以外は全て「プレーヤーの負け」
    else:
        return "lose"


"""
メイン処理の開始
"""
while True:
    print("\n--------------------------------")
    print(" じゃんけんすんで('Д')")
    print("--------------------------------")

    # 初期値を"draw"に設定し、必ず1回はじゃんけんを行う
    # あいこが続く限り繰り返すための内側ループ
    result = "draw"
    while result == "draw":

        # コンピュータの手を0から2までの乱数で決定
        # random.randint(a, b):aからbまでの整数をランダムに返す
        computer_hand = random.randint(0, 2)

        # computer_handの数値を使って、リストから手の名前を取得
        computer_choice = hands[computer_hand]

        # 人間側(プレーヤー)の手の入力を受け取る
        user_input = input("グー(0), チョキ(1), パー(2)から選んで数値を入力して下さい\n")

        try:
            # 上記の入力は文字列なので、int()で整数に変換する
            user_hand = int(user_input)
        except ValueError:
            print("不正な入力です。数字(0, 1, 2)を入力してください。")
            continue # ループの先頭に戻る

        # 入力が正しいか確認するコード
        if user_hand < 0 or user_hand > 2:
            # 入力が0未満　or 2より大きい場合(不正な入力)
            print("---------------------------")
            print("不正な値が入力されました。プログラムを終了します。")
            print("0, 1, 2のいずれかを入力してくれ？( ﾟДﾟ)ﾊｧ?")
            print("---------------------------")
            continue # ループの先頭に戻る
        
        # 入力が0, 1, 2のいずれかだった場合(有効な入力)
        # プレーヤーの手の名前を取得
        user_choice = hands[user_hand] 
        print(f"あなたが選んだ手: {user_choice}")

        # computer_choice結果を表示
        print(f"コンピュータの手: {computer_choice}")

        """
        必要な情報(user_handとcomputer_hand)を関数に渡す
        """
        result = jyanken_jadge(user_hand, computer_hand)

        # 結果に応じたメッセージ
        if result == "draw":
            print("\n**あいこや、もう一回出しな(´-ω-`)")

        elif result == "win":
            print("\nあんたの勝ちやわ('Д')")

        else: # result == "lose"
            print("\nあんたザコやで(´_ゝ｀)")

# 連続プレイするか確認
    play_again = input("\nもういっぺんすんか？(y/n):").lower() # .lower():入力された文字列を全て小文字に変換する

    if play_again != 'y':
        print("\nじゃんけん終わるで。")
        break # 外側のループ終了。プログラム終了



    





    



