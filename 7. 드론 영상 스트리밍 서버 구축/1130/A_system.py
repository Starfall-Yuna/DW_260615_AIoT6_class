import os
import sys
import gc
import esp32

# ESP32-CAM의 시스템 정보
print(os.uname(), '\n')
# MicroPython 버전 정보
print(sys.version, '\n')

# 사용O 메모리, 사용X 메모리 크기 출력
print('Free :', gc.mem_free())
print('Not Free :', gc.mem_alloc(), '\n')

# 기기에 내부 온도 측정 기능이 있는지 확인
if hasattr(esp32,"raw_temperature"):
    f=esp32.raw_temperature()   # 화씨 단위로 측정
    print(f)
    print("Chip temperature C:",(f-32)*5/9, '\n')   # 섭씨로 변환하여 출력
else:
    print("Temperature API unavailable", '\n')

