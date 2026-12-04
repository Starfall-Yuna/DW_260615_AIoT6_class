# [ 문제 ]
# B_camera.py 파일의 내용 참고해서
#   촬영한 사진을 "상하 반전"시키고 "흑백"으로 처리한 내용으로 파일 저장

import camera
import time

# 카메라 초기 설정
#   (사용할 카메라 번호, 이미지 파일 형식, 파일을 임시로 저장할 메모리)
result = camera.init(
    0,
    format=camera.JPEG,
    fb_location=camera.PSRAM
)
if result is False:
    raise RuntimeError("Camera Init Failed")

try:
    # 촬영 해상도 설정 (320*240 픽셀)
    camera.framesize(camera.FRAME_QVGA)
    # 이미지 품질 설정
    camera.quality(15)
    
    # 상하 반전 :: flip()
    camera.flip(1)
    # 흑백 :: EFFECT_BW
    camera.speffect(camera.EFFECT_BW)
    
    time.sleep(2)
    
    # 실질적으로 사진 촬영
    image = camera.capture()
    if not image:
        raise RuntimeError("Capture Failed")
    
    # 'photo.jpg' 이름의 파일 작성 (write binary)
    #  촬영한 이미지 데이터를 파일로 작성
    with open("photo.jpg", "wb") as f:
        f.write(image)
 
    print("Capture Complete")
    
finally:
    camera.deinit()