test_cases = [
    # (ipAddr, netmask, 期待値)
    
    # 基本的なケース
    ("192.168.1.1",   "255.255.255.0",   "192.168.1.0"),    # /24
    ("192.168.1.100", "255.255.255.0",   "192.168.1.0"),    # /24 ホスト部が変わっても同じネットワーク
    ("10.0.0.1",      "255.0.0.0",       "10.0.0.0"),       # /8
    ("172.16.5.10",   "255.255.0.0",     "172.16.0.0"),     # /16

    # サブネットが細かいケース
    ("192.168.1.130", "255.255.255.128", "192.168.1.128"),  # /25
    ("192.168.1.200", "255.255.255.192", "192.168.1.192"),  # /26

    # 境界値
    ("0.0.0.0",       "0.0.0.0",         "0.0.0.0"),        # 全0
    ("255.255.255.255","255.255.255.255", "255.255.255.255"),# 全1
    ("192.168.1.1",   "255.255.255.255", "192.168.1.1"),    # ホストマスク
    ("192.168.1.1",   "0.0.0.0",         "0.0.0.0"),        # マスク全0
]


def ipAdress(ipAddr: str, netmask: str) -> str:
    ipParts = list(map(int, ipAddr.split('.')))
    netmaskParts = list(map(int, netmask.split('.')))
    networkParts = [ ip & mask for ip, mask in zip(ipParts, netmaskParts) ]
    return '.'.join(map(str, networkParts))

for ip, mask, expected in test_cases:
    result = ipAdress(ip, mask)
    status = "✅" if result == expected else "❌"
    print(f"{status} ipAdress({ip}, {mask}) = {result} (期待値: {expected})")