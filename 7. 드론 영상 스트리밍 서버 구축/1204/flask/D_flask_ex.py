# [ 문제 ]
# - http://127.0.0.1:5000 경로로 접속하면,
#       'Home' 문자열을 웹페이지에 출력
# - http://127.0.0.1:5000/camera 경로로 접속하면,
#       'Camera Page' 문자열을 웹페이지에 출력
# - http://127.0.0.1:5000/control 경로로 접속하면,
#       'LED Control' 문자열을 웹페이지에 출력

from flask import Flask

# Flask 웹 서버(app) 생성
app = Flask(__name__)

@app.route('/')   # http://127.0.0.1:5000 접속
def home():
    return '<h1>Home</h1>'
@app.route('/camera')   # http://127.0.0.1:5000/camera 접속
def camera():
    return '<h1>Camera Page</h1>'
@app.route('/control')   # http://127.0.0.1:5000/control 접속
def control():
    return '<h1>LED Control</h1>'

# 웹 서버 실행
if __name__ == '__main__':
    app.run(port=5000)  