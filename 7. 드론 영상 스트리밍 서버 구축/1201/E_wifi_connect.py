import network
import time

# 접속할 공유기 이름, 비밀번호
ssid = 'DW503'
password = 'dwa503**'

# 와이파이 연결하는 함수
def connect():
    # STA 모드 설정 + 활성화
    sta = network.WLAN(network.STA_IF)
    sta.active(True)
    
    # 지정된 공유기에 연결 시도
    sta.connect(ssid, password)
        
    # 최대 30초(1초*30번)간 공유기 접속 대기
    for i in range(30):
        if sta.isconnected():   # 1초 단위로 확인했을 때 연결이 되었다면, 대기 중단
            break
        print("Wi-Fi connecting...")
        time.sleep(1)
        
    if not sta.isconnected():
        print('연결에 실패하였습니다.')
    else:
        print('연결에 성공하였습니다.')
        print('IP:', sta.ifconfig()[0])   # ip주소
        
# 와이파이 연결 함수 실행
connect()

  