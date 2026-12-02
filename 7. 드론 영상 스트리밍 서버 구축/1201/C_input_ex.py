# [ 문제 ]
# 아래와 같은 동작을 무한 반복하는 프로그램 작성 (프로그램 종료 시, 플래시 LED 끄기)
#  * 플래시 LED의 세기와 지속 시간을 사용자에게 입력받기
#   - 세기(0~1023)와 지속시간(1~10) 입력이 범위 안의 값이라면,
#      입력받은 세기와 시간만큼 플래시 LED를 작동한 후 끄기
#   - 둘 중 하나라도 -1 값을 가진다면, 반복문 및 프로그램 종료
#   - 범위 밖의 값이라면, '올바른 값을 입력하시오.' 에러메시지 출력 후 다시 입력받기

from machine import Pin, PWM
import time

# 4번 핀 설정 (PWM 방식, 처음엔 꺼져있음)
flash = PWM(Pin(4), freq = 1000, duty = 0)

try:
    while True:
        # 출력 세기와 지속시간 입력 받기
        d = int(input('LED 세기 입력(0 ~ 1023): '))
        t = int(input('LED 지속시간 입력(1 ~ 10): '))
        
        # 범위 안의 값이라면, LED 작동
        if 0<=d<=1023 and 1<=t<=10:
            flash.duty(d)
            time.sleep(t)
            flash.duty(0)
        # 둘 중 하나라도 -1을 가진다면, 반복문 탈출
        elif d==-1 or t==-1:
            break
        # 범위 밖의 값이라면, 에러메시지 출력
        else:
            print('올바른 값을 입력하세요.')
finally:
    # PWM방식 -> 일반 출력 핀 설정
    flash.deinit()
    Pin(4, Pin.OUT, value = 0)



