# [ 문제 ]
# 프로그램 실행 후 3초 타이머에 대한 출력을 수행하고,
# 3차례의 촬영을 통해, 아래 3가지의 이미지 파일을 장치에 저장할 것
#   - 원본 사진 (original.jpg)
#   - 흑백 처리 사진 (blackwhite.jpg)
#   - 상하좌우 반전 사진 (reverse.jpg)
# 카메라 사용 종료 진행하며 마무리하기

import camera
import time

# 카메라 사용 초기 설정
result = camera.init(
    0,
    format=camera.JPEG,
    fb_location=camera.PSRAM
)
if result is False:
    raise RuntimeError("Camera Init Failed")   # 시간 초과 에러 (즉시 실행종료)

# 3초 타이머 출력 (3 -> 2 -> 1)
for i in range(3, 0, -1):
    print(i)
    time.sleep(1)

try:
    camera.framesize(camera.FRAME_QVGA)   # 촬영 해상도 설정
    camera.quality(10)   # 이미지 품질 설정
    
    time.sleep(2)   # 위의 카메라 촬영 설정 2초동안 대기
    
    # 실질적인 사진 촬영 (원본 사진)
    image = camera.capture()
    if not image:
        raise RuntimeError('촬영 실패')
    
    # 위에서 촬영한 결과를 'original.jpg' 삽입
    with open('original.jpg', 'wb') as f:
        f.write(image)
    
    # 흑백 사진 촬영
    camera.speffect(camera.EFFECT_BW)
    # [원본 사진을 촬영한 이후, 임시 저장공간(버퍼)에 남아있는 잔재물 비워주기]
    #   => 무의미한 촬영을 수행하여 설정값의 딜레이 해소
    for i in range(3):
        camera.capture()
        time.sleep_ms(100)
    
    time.sleep(2)
    
    image = camera.capture()
    
    with open('blackwhite.jpg', 'wb') as f:
        f.write(image)
        
    # 상하좌우 사진 촬영
    camera.speffect(camera.EFFECT_NONE)
    camera.flip(1)
    camera.mirror(1)
    #   => 무의미한 촬영을 수행하여 설정값의 딜레이 해소
    for i in range(3):
        camera.capture()
        time.sleep_ms(100)
    
    time.sleep(2)
    
    image = camera.capture()
    
    with open('reverse.jpg', 'wb') as f:
        f.write(image)
finally:
    # 카메라 설정 해제
    camera.deinit()