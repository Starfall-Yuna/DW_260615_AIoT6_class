from machine import Pin
import time

# 4번 출력 핀 설정 (초기엔 LED 끔)
#   (AI Thinker 위의 플래시 LED, 켜기(1) 끄기(0))
led = Pin(4, Pin.OUT, value = 0)

try:
    for i in range(5):
        led.value(1)   # 1초동안 플래시 켜기
        time.sleep(1)
        
        led.value(0)   # 1초동안 플래시 끄기
        time.sleep(1)
finally:
    led.value(0)    # 프로그램 종료 직전에, LED 끄기