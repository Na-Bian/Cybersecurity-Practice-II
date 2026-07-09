#!/usr/bin/env python3
from scapy.layers.inet import ICMP, IP
from scapy.layers.l2 import Ether
from scapy.packet import Raw
from scapy.sendrecv import sendp, sniff

IFACE = "ens33"                # 虚拟机网卡
TARGET_IP = "1.2.3.4"          # 要伪造的 IP

HOST_A_IP = None               # HOST A 的 IP 地址

host_a = {"ip": HOST_A_IP, "mac": None}

def learn_host_from_request(pkt):
    """从收到的 ICMP 请求中提取 Host A 的身份"""
    if host_a["ip"] is not None:
        return
    if IP in pkt and ICMP in pkt:
        if pkt[IP].dst == TARGET_IP and pkt[ICMP].type == 8:
            host_a["ip"] = pkt[IP].src
            host_a["mac"] = pkt.src          # 二层源 MAC
            print(f"[*] 发现 Host A: {host_a['ip']}  (MAC: {host_a['mac']})")

def icmp_reply_handler(pkt):
    """伪造 ICMP Echo Reply"""
    if host_a["ip"] is None:
        learn_host_from_request(pkt)
        if host_a["ip"] is None:
            return

    if IP in pkt and ICMP in pkt:
        if pkt[IP].dst == TARGET_IP and pkt[ICMP].type == 8:
            if pkt[IP].src == host_a["ip"]:
                print(f"[>] 收到 Request id={pkt[ICMP].id} seq={pkt[ICMP].seq}")
                data = pkt[Raw].load if Raw in pkt else b''
                reply = IP(src=TARGET_IP, dst=host_a["ip"]) / \
                        ICMP(type=0, id=pkt[ICMP].id, seq=pkt[ICMP].seq) / \
                        data
                sendp(Ether(dst=host_a["mac"]) / reply, iface=IFACE, verbose=False)
                print(f"[<] 已发送 Reply 给 {host_a['ip']}")

def main():
    print(f"[*] 监听接口 {IFACE}，等待发往 {TARGET_IP} 的 ICMP 请求...")
    sniff(iface=IFACE, filter="icmp", prn=icmp_reply_handler)

if __name__ == "__main__":
    main()