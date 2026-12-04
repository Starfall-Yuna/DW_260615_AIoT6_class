import network
import socket
import time

# [ 와이파이 연결 ]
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


# [ 웹 서버 생성 ] -> 소켓 생성
#   (네트워크 상 데이터 송수신에 사용(CAM장치 - 웹사이트 접속하는 기기))
s = socket.socket()
s.bind(('0.0.0.0', 80))
s.listen(1)


count = 0

# [ 사용자의 요청 처리 ]
try:
    while True:
        # 사용자의 접속을 대기 + 수락
        #   - conn :: 사용자의 기기와 데이터 송수신에 쓰이는 소켓 내용
        #   - addr :: 사용자의 기기의 주소값
        conn, addr = s.accept()
        
        # 사용자가 원하는 동작
        #   1. 웹사이트 내용 확인
        try:
            # 사용자의 요청 받기 + 저장
            data = conn.recv(1024)
            
            # 기능 구현
            if b"GET /up " in data:   # 요청 내용 중, GET방식의 '/up' 내용이 있는가?
                count += 1
            elif b"GET /down " in data:
                count -= 1
            elif b"GET /reset " in data:
                count = 0
            
            # [ 웹에 표현할 HTML 작성 ]
            #   {count} :: Python 코드 상의 count 변수값 탐색
            html = f"""
            <h1>Web Counter</h1>
            <p>Count : {count}</p>

            <a href="/up">Increase</a>
            <a href="/down">Decrease</a>
            <a href="/reset">Reset</a>
            """
            
            # 요청에 대해 응답하기
            #   (응답 상태, 응답 형식, 응답 후 연결 상태)
            conn.write(
                b"HTTP/1.1 200 OK\r\n"
                b"Content-Type: text/html\r\n"
                b"Connection: close\r\n\r\n"
            )
            conn.write(html.encode())
        finally:
            conn.close()
finally:
    s.close()
    sta.active(False)


