from machine import Pin,PWM
import time

# 33번 핀의 LED는 1이 꺼짐, 0이 켜짐
led = Pin(33, Pin.OUT, value = 1)
# 4번 핀의 LED는 0이 꺼짐, 1이 켜짐
flash = PWM(Pin(4), freq = 1000, duty = 0)

try:
    # 33번 핀 LED 켜기 (계속 켜져있음)
    led.value(0)
    
    while True:
        # 4번 핀 플래시 LED 1초 간격으로 밝아졌다가 어두워졌다가를 반복
        for d in (0, 100, 200, 300, 200, 100) :
            flash.duty(d)
            time.sleep(1)
finally:
    # 33번 핀 LED 끄기
    led.value(1)
    # 4번 핀 플래시 LED는 PWM 방식->일반 출력 모드 변환
    flash.deinit()
    Pin(4, Pin.OUT, value = 0)