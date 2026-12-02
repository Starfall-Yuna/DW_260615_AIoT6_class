from machine import Pin,PWM
import time

# 4번 핀의 플래시 LED를 PWM 방식 출력 핀 설정
p=PWM(Pin(4),freq=1000,duty=0)

try:
    # 총 3번 반복
    for v in range(3):
        # 첫번째 리스트 :: 0부터 500까지 10씩 증가
        # 두번째 리스트 :: 500부터 0까지 10씩 감소
        #   LED 세기 (0 -> 500 -> 0 변동)
        for v in list(range(0,501,10))+list(range(500,-1,-10)):
            p.duty(v)
            time.sleep_ms(30)   # 30ms 간격으로 밝기 변동
finally:
    # 4번 핀 일반 출력 모드로 설정
    p.deinit()
    Pin(4,Pin.OUT,value=0)