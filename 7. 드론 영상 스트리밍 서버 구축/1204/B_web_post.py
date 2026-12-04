import network
import socket
import time
from machine import Pin

# [ 공유기 연결 설정 ]
ssid = 'DW503'
password = 'dwa503**'

sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.connect(ssid, password)
while not sta.isconnected():
    time.sleep(1)
print('http://' + sta.ifconfig()[0])

# [ 플래시 LED 핀 설정 ]
flash = Pin(4, Pin.OUT, value = 0)

# [웹에 표현할 HTML 내용 정의 ]
html = """
<h1>LED Control</h1>

<form action="/on" method="POST">
    <button>ON</button>
</form>

<form action="/off" method="POST">
    <button>OFF</button>
</form>
"""

# [ 웹 서버(소켓) 생성 ]
s = socket.socket()
s.bind(('0.0.0.0', 80))
s.listen(1)

# [ 사용자 요청 처리 ]
try:
    while True:
        conn, addr = s.accept()
        
        try:
            # 사용자의 요청 받음
            data = conn.recv(1024)
            
            # 기능 수행
            if b'POST /on' in data:
                flash.on()
            elif b'POST /off' in data:
                flash.off()
            
            # 사용자에게 응답을 보냄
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
    flash.off()




