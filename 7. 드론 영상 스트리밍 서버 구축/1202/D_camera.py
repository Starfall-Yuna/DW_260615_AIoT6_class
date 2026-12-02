# 카메라를 지원하는 별도 펌웨어 설치 필요

try:
    import camera
    
    # camera 라이브러리 기능들 상태값들 확인
    print(dir(camera))
except ImportError:
    print('카메라 지원 펌웨어가 없습니다.')