# Flask :: Python의 웹 개발 프레임워크
from flask import Flask

# Flask 기반 "웹 서버(app) 생성" (백엔드)
app = Flask(__name__)

@app.route('/')   # http://127.0.0.1:5000 접속하였을 때, home() 실행
def home():
    return '<h1>Hello World!!!</h1>'

# @GetMapping('/')
# public void home(){  
# }

# __name__ :: 해당 파일을 실행시키는 파일 이름 (간접 실행/직접 실행 확인)
#   => 해당 파일을 직접 실행 :: __name__ 값은 '__main__'
if __name__ == '__main__':
    app.run(port=5000)   # 5000번 포트 통해, "웹 서버 실행" (:5000)