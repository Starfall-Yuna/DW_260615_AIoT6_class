import network
import socket
import time
import camera

# [1] 와이파이 연결

ssid = "DW503"
password = "dwa503**"

sta = network.WLAN(network.STA_IF)
sta.active(True)

if not sta.isconnected():
    sta.connect(ssid, password)

    for i in range(30):
        if sta.isconnected():
            break

        print("연결 대기 중...")
        time.sleep(1)

if sta.isconnected():
    print("연결 성공!")
    print("http://" + sta.ifconfig()[0])
else:
    raise RuntimeError("연결 실패")


# [2] 카메라 초기 설정

result = camera.init(
    0,
    format=camera.JPEG,
    fb_location=camera.PSRAM
)

if result is False:
    raise RuntimeError("Camera Init Failed")

# 촬영 해상도 설정 (320 * 240)
camera.framesize(camera.FRAME_QVGA)

# 이미지 품질 설정
camera.quality(15)

time.sleep(2)


# [3] 웹 서버 생성

server = socket.socket()
server.bind(("0.0.0.0", 80))
server.listen(1)


# [4] 사용자의 요청 처리

try:
    while True:

        # 사용자의 접속 대기 및 수락
        conn, addr = server.accept()

        try:
            # 사용자의 요청 받기
            conn.recv(1024)

            # 사용자에게 영상 데이터를 보낼 것이라고 알림
            #  * Content-Type 내용 ::
            #     여러 장의 사진 연속적 받아옴, 새로운 사진이 들어올 때마다 갱신
            #     frame 이름을 통해, 각각의 새로운 사진에 접근 예정
            conn.write(
                b"HTTP/1.1 200 OK\r\n"
                b"Content-Type: multipart/x-mixed-replace; boundary=frame\r\n"
                b"Connection: close\r\n\r\n"
            )

            # 사진 촬영 및 전송 반복
            while True:

                # 사진 촬영
                image = camera.capture()

                # 촬영 실패 시 다시 촬영
                if not image:
                    continue

                # 전송할 사진에 대한 정보 전달
                #   frame :: 실시간으로 촬영되는 새로운 사진 하나하나
                #   이미지 데이터를 jpeg 형식으로 전송
                conn.write(
                    b"--frame\r\n"
                    b"Content-Type: image/jpeg\r\n"
                )

                # 사진의 용량 전달
                conn.write(
                    f"Content-Length: {len(image)}\r\n\r\n".encode()
                )

                # 실제 사진 데이터 전송
                conn.write(image)

                # 사진 데이터의 끝 구분
                #   다시 촬영을 진행하기 전에, 이전 사진 데이터 마무리
                conn.write(b"\r\n")

                # 다음 사진 촬영까지 잠시 대기
                time.sleep(0.1)

        except OSError:
            print("사용자 연결 종료")

        finally:
            conn.close()

finally:
    # 프로그램 종료 시 사용했던 자원 정리
    server.close()
    camera.deinit()
    sta.active(False)