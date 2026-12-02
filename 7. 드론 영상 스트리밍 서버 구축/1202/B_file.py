import os

# '/' 경로의 파일, 폴더 출력
print(os.listdir('/'))

# '/test.txt' 이름/경로의 파일을 작성(write)/저장
with open('/test.txt', 'w') as f:
    f.write('Hello World!!!')   # 해당 파일에 텍스트 추가

# '/test.txt' 이름의 파일을 읽어들임(read)
with open('/test.txt', 'r') as f:
    print(f.read())   # 해당 파일의 내용 출력