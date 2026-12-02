from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime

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

    # じゃんけん処理
    is_settai = request.form.get("is_settai")

    if is_settai == "on":
        if hand == None:
            hand = "rock"
            cpu = "scissor"
        else:
            if hand == "rock":
                cpu = "scissor"

            elif hand == "scissor":
                cpu = "paper"

            elif hand == "paper":
                cpu = "rock"

        result_message = "{}の勝ち".format(name)

    else:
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

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu)

# 占いアプリ
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    birthday_str = request.form.get("birthday", "")
    name = request.form.get("name", "").strip()

    results_table = [5, 1, 3, 2, 4]

    messages = {
        1: "今日は少し慎重に行動するとよいでしょう。",
        2: "小さな努力が実を結ぶ一日になりそうです。",
        3: "新しいことに挑戦するチャンスです！",
        4: "周囲の人との交流を大切にしましょう。",
        5: "最高の運勢です！自信を持って行動しましょう！"
    }

    try:
        # 生年月日を日付型に変換
        birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")

        # 現在日付を整数に変換
        today_int = int(datetime.now().strftime("%Y%m%d"))

        # 生年月日を整数に変換
        birth_int = int(birth_date.strftime("%Y%m%d"))

        # 占い結果を計算
        diff = abs(today_int - birth_int)

        index = (diff * len(name)) % 5

        uranai_rank = results_table[index]

        result_message = messages[uranai_rank]

        # 名前が未入力の場合
        if not name:
            uranai_rank = 1
            result_message = "入力不備で占えませんでした"

    except ValueError:
        uranai_rank = 1
        result_message = "入力不備で占えませんでした"

    return render_template(
        'uranai_play.html',
        name=name,
        uranai_rank=uranai_rank,
        result_message=result_message
    )

    

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)
