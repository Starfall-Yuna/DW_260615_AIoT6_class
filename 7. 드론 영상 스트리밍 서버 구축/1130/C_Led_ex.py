# [ 문제 ]
#   - 1초간, 33번 핀의 LED를 켜고 4번 핀의 플래시를 끔
#   - 1초간, 33번 핀의 LED를 끄고 4번 핀의 플래시를 켬
# 위와 같은 동작을 무한히 반복하는 프로그램 작성
#  (프로그램 종료시 두 LED 모두 끔)

# 33번 핀의 빨간색 LED 끔(1), 켬(0)
# 4번 핀의 플래스 LED 끔(0), 켬(1)

from machine import Pin
import time

led = Pin(33, Pin.OUT, value = 1)
flash = Pin(4, Pin.OUT, value = 0)

try:
    while True:
        led.value(0)
        flash.value(0)
        time.sleep(1)
        
        led.value(1)
        flash.value(1)
        time.sleep(1)
finally:
    led.value(1)
    flash.value(0)