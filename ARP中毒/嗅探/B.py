"""
捕获本机收到的 TCP/UDP 报文并打印五元组信息
"""

import argparse
from datetime import datetime

from scapy.layers.inet import IP, TCP, UDP
from scapy.sendrecv import sniff


def print_packet(pkt):
    """每个包到达时提取并打印五元组信息"""
    if not pkt.haslayer(IP):
        return

    ip = pkt[IP]
    ts = datetime.now().strftime("%H:%M:%S.%f")[:-3]

    if pkt.haslayer(TCP):
        proto = "TCP"
        sport = pkt[TCP].sport
        dport = pkt[TCP].dport
    elif pkt.haslayer(UDP):
        proto = "UDP"
        sport = pkt[UDP].sport
        dport = pkt[UDP].dport
    else:
        return

    print(f"[{ts}] {proto}  {ip.src}:{sport} -> {ip.dst}:{dport}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="捕获本机收到的 TCP/UDP 报文并打印五元组信息")
    parser.add_argument("--iface", default=None, help="抓包接口")
    parser.add_argument("--dst-port", type=int, default=None, help="只抓目的端口为指定值的报文")
    parser.add_argument("--udp", action="store_true", help="抓 UDP（默认抓 TCP）")
    args = parser.parse_args()

    proto_filter = "udp" if args.udp else "tcp"
    proto_filter += f" and dst port {args.dst_port}" if args.dst_port else ""
    iface_text = args.iface or "默认接口"
    print(f"开始抓包：iface={iface_text}, filter={proto_filter}（Ctrl+C 停止）...")
    # filter 只放行指定协议和目的端口的报文，store=False 避免内存堆积
    sniff(iface=args.iface, filter=proto_filter, prn=print_packet, store=False, promisc=False)
