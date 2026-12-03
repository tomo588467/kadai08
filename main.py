from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # リストの中からランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])

     # 接待モードのチェック状態を取得

    entertainment = request.form.get("entertainment")

    # 接待モードの処理

    if entertainment == "on":

        # 手が未選択の場合はグーとして扱う

        if hand is None:

            hand = "rock"

        # CPUが必ず負ける手を出す

        if hand == "rock":

            cpu = "scissor"

        elif hand == "scissor":

            cpu = "paper"

        elif hand == "paper":

            cpu = "rock"

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 【追加】プレイヤーが勝ったかどうかを判定
    is_win = result_message == "{}の勝ち".format(name)

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win) # 【追加】勝利判定をHTMLに渡す

# 4. 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')
from datetime import datetime
# 5. 占いデータ送信先と占い結果表示画面
@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    # 名前と生年月日を取得
    name = request.form.get("name")
    birthday = request.form.get("birthday")

    try:
        # 入力不備の確認
        if not name or not name.strip() or not birthday:
            raise ValueError

        # 現在日付を数値化
        today = int(datetime.now().strftime("%Y%m%d"))

        # 生年月日を数値化
        birth = int(datetime.strptime(
            birthday, "%Y-%m-%d"
        ).strftime("%Y%m%d"))

        # 減算結果の絶対値
        difference = abs(today - birth)

        # 名前の文字数
        name_length = len(name)

        # 掛け算
        calculation = difference * name_length

        # 5で割った余り
        remainder = calculation % 5

        # 占い結果を取得
        fortune_list = [5, 1, 3, 2, 4]
        result = fortune_list[remainder]

        # 占いメッセージ
        if result == 5:
            result_message = "大吉！最高の一日になるでしょう。"
        elif result == 4:
            result_message = "中吉！良いことが起こりそうです。"
        elif result == 3:
            result_message = "小吉！小さな幸せが見つかるでしょう。"
        elif result == 2:
            result_message = "吉！落ち着いて行動しましょう。"
        else:
            result_message = "凶！今日は慎重に過ごしましょう。"

    except ValueError:
        result = 1
        result_message = "入力不備で占えませんでした"

    return render_template('uranai_play.html',
                           name=name,
                           birthday=birthday,
                           result=result,
                           result_message=result_message)

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)
    
    
