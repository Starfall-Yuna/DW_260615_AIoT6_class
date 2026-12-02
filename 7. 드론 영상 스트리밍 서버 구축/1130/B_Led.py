from machine import Pin
import time

# 33번 출력 핀 설정 (초기엔 LED 끔)
#   (업로드 보드 위의 빨간색 LED, 켜기(0) 끄기(1))
led = Pin(33, Pin.OUT, value = 1)

try:
    for i in range(5):
        led.value(0)   # 1초동안 LED 켜기
        time.sleep(1)
        
        led.value(1)   # 1초동안 LED 끄기
        time.sleep(1)
finally:
    led.value(1)    # 프로그램 종료 직전에, LED 끄기
    