# [실행 순서]
# 1. Thonny - CAM 영상 스트리밍 코드 먼저 실행하고
# 2. VsCode - 현재 파일 실행 

from flask import Flask, Response
from urllib.request import urlopen

# ESP32-CAM의 영상 송출 주소 (Thonny에서 확인)
camera_url = "http://192.168.1.163"

# Flask 웹 서버 생성
app = Flask(__name__)


# [1] 메인 웹페이지 제공 (http://127.0.0.1:5000)
@app.route("/")
def index():
    return """
        <h1>ESP32-CAM 실시간 영상</h1>
        <img src="/video_feed" width="640" height="480">
    """
# [2] ESP32-CAM의 영상 데이터를 받아서 전달하는 함수
def send_video():

    # ESP32-CAM 웹 서버를 불러오기
    # camera :: Thonny에서 생성하는 실시간 스트리밍 영상
    camera = urlopen(camera_url, timeout=5)

    try:
        while True:

            # ESP32-CAM에서 보내는 영상 데이터를 읽어들임 (최대 4096바이트 읽어들임)
            data = camera.read1(4096)

            # 받아온 데이터가 없다면 반복 종료
            if not data:
                break

            # 받아온 데이터를 웹 브라우저로 전달
            # yield :: 들어오는 이미지를 순차적으로 웹사이트 "전달"
            #   (Thonny에서 촬영하는 이미지 -> 웹사이트 전달)
            yield data

    finally:
        # ESP32-CAM과의 연결 종료
        camera.close()


# [3] 영상 데이터 제공
@app.route("/video_feed")
def video_feed():

    # 영상 데이터를 HTTP 응답으로 전송
    return Response(
        send_video(),   # Thonny에서 전달받은 영상
        content_type="multipart/x-mixed-replace; boundary=frame"
    )


# [4] Flask 웹 서버 실행
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # 실행 결과 :: 127.0.0.1:5000 링크 생성