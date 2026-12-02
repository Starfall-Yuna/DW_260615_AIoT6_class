# [ 문제 ]
#   C_web.py 파일의 내용을 참고하시고
#   'On'과 'Off'이라 적힌 <a> 태그가 있는 웹사이트를 올리고
#   요소를 누를때마다 LED가 제어되는 프로그램 작성

from machine import Pin
import network
import time
import socket   # 소켓 :: 네트워크로 데이터 송수신에 사용

led = Pin(4, Pin.OUT, value = 0)

# [ 와이파이 연결 ]
# 접속할 공유기 이름, 비밀번호
ssid = 'DW503'
password = 'dwa503**'

# STA 모드 설정 + 활성화
sta = network.WLAN(network.STA_IF)
sta.active(True)

# 최대 30초동안 와이파이 연결 시도
if not sta.isconnected():
    sta.connect(ssid, password)
    for i in range(30):
        if sta.isconnected():
            break
        print('연결 대기 중...')
        time.sleep(1)

# 연결 여부에 따라, 에러 발생 또는 웹페이지 주소 출력
if sta.isconnected():
    print('연결 성공!')
    print('http://' + sta.ifconfig()[0])
else:
    raise RuntimeError('연결 실패')


# [ 웹에 표시할 HTML 구성 ]
html = '''
<h1>LED Control</h1>
<a href='/on'>on</a>    <!-- http://192.168.1.163/on -->
<a href='/off'>off</a>    <!-- http://192.168.1.163/off -->
'''


# [ 웹 서버 생성 ] -> Socket 생성
# 소켓 생성
server = socket.socket()
# 기본적인 환경 설정
#   - IP 주소 :: 접속을 성공한 ESP32-CAM의 고유 IP 주소
#      0.0.0.0 :: 공유기 네트워크 상의 모든 IP주소에 대해 접속 시도
#   - 포트 번호 :: 서비스 번호 (웹 통신은 보통 80)
server.bind(('0.0.0.0', 80))
# 접속 대기열 설정
server.listen(1)


# [ 서버 연결 요청 ]
try:
    while True:
        # 접속 요청 및 허용
        #   - conn :: CAM과 통신하는 데에 사용되는 소켓 정보
        #   - addr :: CAM 기기의 IP주소, 포트번호 ('0.0.0.0', 80)
        conn, addr = server.accept()
        
        try:
            # 접속하는 기기 -> CAM(프로그램/소켓) 요청을 1024바이트까지 받음
            # 접속하는 기기에서 요청하는 데이터를 data에 저장
            data = conn.recv(1024)
            
            # on 클릭 :: data = b'GET /on' 요청
            # off 클릭 :: data = b'GET /off' 요청
            if b'GET /on' in data:
                led.on()
            elif b'GET /off' in data:
                led.off()
            
            # CAM(프로그램/소켓) -> 접속하는 기기, 아래의 내용 응답으로 전달함
            #   (header :: 응답 상태, 응답 형식, 연결 상태)
            conn.write(
                b"HTTP/1.1 200 OK\r\n"
                b"Content-Type: text/html\r\n"
                b"Connection: close\r\n\r\n"
            )
            # html 문서 내용 응답으로 보냄 (body)
            conn.write(html.encode())
        finally:
            conn.close()
finally:
    server.close()
    sta.active(False)


