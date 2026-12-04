from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def load_html():
    # 외부의 html 파일을 웹페이지 출력
    return render_template('main.html')

if __name__ == '__main__':
    app.run(port=5000)