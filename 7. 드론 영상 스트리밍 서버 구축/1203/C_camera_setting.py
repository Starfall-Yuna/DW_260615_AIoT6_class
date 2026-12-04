import camera
import time

result = camera.init(
    0,
    format=camera.JPEG,
    fb_location=camera.PSRAM
)
if result is False:
    raise RuntimeError("Camera Init Failed")

try:
    camera.framesize(camera.FRAME_QVGA)
    
    # [ 카메라 추가 설정 ]
    # 밝기 설정 (-2 ~ 2 설정)
    # camera.brightness(2)
    # 명암 대비 설정 (-2 ~ 2 설정)
    # camera.contrast(2)
    # 채도 설정 (-2 ~ 2 설정)
    # camera.saturation(-2)
    # 상하 반전 (1은 적용, 0은 미적용)
    camera.flip(1)
    # 좌우 반전 (1은 적용, 0은 미적용)
    camera.mirror(1)
    
    # [ 이미지 효과 ]
    camera.speffect(camera.EFFECT_NONE)     # 일반 이미지
    # ㅊ     # 흑백 효과
    # camera.speffect(camera.EFFECT_NEG)    # 색상 반전 효과
    # camera.speffect(camera.EFFECT_RETRO)  # 복고풍 효과
    # camera.speffect(camera.EFFECT_RED)    # 붉은색 효과
    # camera.speffect(camera.EFFECT_GREEN)  # 초록색 효과
    # camera.speffect(camera.EFFECT_BLUE)   # 파란색 효과
    
    time.sleep(2)
    
    image = camera.capture()
    if not image:
        raise RuntimeError('촬영 실패')
    
    with open('effect.jpg', 'wb') as f:
        f.write(image)
finally:
    camera.deinit()
    
    