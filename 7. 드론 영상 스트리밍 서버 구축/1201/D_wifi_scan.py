import network

# 기기에 대해 STA 모드 설정 + 네트워크 활성화
#   (외부 기기에 접속할 수 있는 모드로 설정)
sta = network.WLAN(network.STA_IF)
sta.active(True)

# 보안 방식에 따른 이름 설정 (딕셔너리)
auth = {
    0: "OPEN",
    1: "WEP",
    2: "WPA-PSK",
    3: "WPA2-PSK",
    4: "WPA/WPA2-PSK",
    5: "WPA2-Enterprise",
    6: "WPA3-PSK",
    7: "WPA2/WPA3-PSK"
}

# 근처의 접속할 수 있는 기기 스캔
for n in sta.scan():
    # 각 기기마다 이름, 신호 세기, 인증 방식 출력
    print('ssid:', n[0])
    print('rssi:', n[3])
    print('auth:', auth[n[4]])
    print()