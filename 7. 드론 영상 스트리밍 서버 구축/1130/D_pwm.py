from machine import Pin, PWM
import time

# 4번 핀의 플래시 LED를 PWM 방식 출력 핀 설정
#   - freq :: 주파수 (1초에 몇번을 껐다 킬 것인가)
#   - duty :: 출력 세기 (0 ~ 1023)
flash = PWM(Pin(4), freq = 1000, duty = 0)

try:
    # 출력 세기를 1초씩 유지하면서 5차례 변화함
    for d in (0, 100, 250, 500, 0):
        flash.duty(d)
        time.sleep(1)
finally:
    # PWM 방식의 설정 해제 + 4번 핀 일반 출력 모드 설정
    flash.deinit()
    Pin(4, Pin.OUT, value = 0)