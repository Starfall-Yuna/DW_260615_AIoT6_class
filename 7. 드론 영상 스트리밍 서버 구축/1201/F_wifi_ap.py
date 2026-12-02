import network
import time

# 기기에 대해 AP 모드 설정
#   AP 모드 :: 다른 기기가 접속해올 수 있는 모드
ap = network.WLAN(network.AP_IF)

# 프로그램 실행 중에만 CAM에 접속 가능하게끔
try:
    ap.active(True)
    ap.config(
        essid = 'CAM6311', 
        password = '6311'
    )
    
    # AP모드 유지하기 위해
    while True:
        time.sleep(1)
finally:
    ap.active(False)