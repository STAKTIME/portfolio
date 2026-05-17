from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Если пришёл POST-запрос (например, из формы обратной связи)
    if request.method == 'POST':
        email = request.form.get('email')
        text = request.form.get('text')
        # Здесь можно сохранить данные или отправить письмо
        print(f"Получено сообщение от {email}: {text}")
        # После обработки POST остаёмся на той же странице с якорем #feedback
        return render_template('index.html',
                               button_python=request.args.get('button_python'),
                               button_discord=request.args.get('button_discord'),
                               button_html=request.args.get('button_html'),
                               button_db=request.args.get('button_db'))

    # GET-запрос: читаем параметры кнопок из URL (для показа проектов)
    button_python = request.args.get('button_python')
    button_discord = request.args.get('button_discord')
    button_html = request.args.get('button_html')
    button_db = request.args.get('button_db')
    return render_template('index.html',
                           button_python=button_python,
                           button_discord=button_discord,
                           button_html=button_html,
                           button_db=button_db)

if __name__ == "__main__":
    app.run(debug=True)