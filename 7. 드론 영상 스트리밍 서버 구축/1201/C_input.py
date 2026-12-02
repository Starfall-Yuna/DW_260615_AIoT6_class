from machine import Pin

led = Pin(4, Pin.OUT, value = 0)

try:
    while True:
        command = input('on / off / quit: ')
        
        # on 입력 :: led 켜기
        # off 입력 :: led 끄기
        # quit 입력 :: 프로그램 종료
        if command == 'on':
            led.value(1)
        elif command == 'off':
            led.value(0)
        elif command == 'quit':
            break
        else:
            print('잘못된 입력입니다.')
finally:
    led.value(0)   # 프로그램 종료할 시, LED 끄기