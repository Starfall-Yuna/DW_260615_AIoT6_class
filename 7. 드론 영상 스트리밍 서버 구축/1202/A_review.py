from machine import Pin
import network
import time

ssid = 'DW503'
password = 'dwa503**'

led = Pin(4, Pin.OUT, value = 0)

def wifi_connect():
    # STA 모드 설정 + 활성화
    sta = network.WLAN(network.STA_IF)
    sta.active(True)
    
    # 연결된 와이파이가 없다면,
    if not sta.isconnected():
        # 지정된 공유기로 연결 시도
        sta.connect(ssid, password)
        
        # 최대 30초동안 연결 상태 확인
        # 와이파이 접속 시도 중(30초) :: 1초 간격으로 깜빡거리게끔 설정
        for i in range(30):
            if sta.isconnected():
                break
            
            led.on()
            time.sleep(0.5)
            led.off()
            time.sleep(0.5)
    
    # 와이파이 연결에 사용한 sta 결과물 반환
    return sta


# 와이파이 접속 중 :: LED 점등 유지
# 와이파이 접속 해제(프로그램 종료) :: LED 소등
#   함수 외부에 대해, try-finally 추가 필요
try:
    result = wifi_connect()

    if result.isconnected():
        print('연결 성공')
        print('IP:', result.ifconfig()[0])
        led.on()
    
    # 접속 유지를 위해 무한 반복
    while True:
        time.sleep(1)
    
finally:
    led.off()


