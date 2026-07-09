# 客户端
import argparse
import random
import socket

from utils import validate_dh_params, build_init_message, parse_reply_message

IP_A = "192.168.60.2"  # client的IP地址
IP_B = "192.168.60.1"  # server的IP地址
DEFAULT_PORT = 50000


def main():
    parser = argparse.ArgumentParser(description="DH key exchange UDP client")
    parser.add_argument("prime", type=int)
    parser.add_argument("primitive_root", type=int)
    parser.add_argument("--server-ip", default=IP_B)
    parser.add_argument("--client-ip", default="", help="local IP to bind, empty means OS chooses")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--client-port", type=int, default=0)
    parser.add_argument("--client-id", default="HostA")
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args()
    validate_dh_params(args.prime, args.primitive_root)

    # 获取私有的随机数a
    a = random.randint(2, args.prime - 2)
    # 计算客户端公开计算值 Ya = g^a mod p
    y_a = pow(args.primitive_root, a, args.prime)
    request = build_init_message(args.client_id, args.prime, args.primitive_root, y_a)

    print("Client DH parameters")
    print(f"p = {args.prime}")
    print(f"g = {args.primitive_root}")
    print(f"private a = {a}")
    print(f"public Ya = {y_a}")
    print(f"send to {args.server_ip}:{args.port}: {request}")

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(args.timeout)

        if args.client_ip:
            sock.bind((args.client_ip, args.client_port))

        # 通过UDP将客户端公开计算值Ya发送给服务器
        sock.sendto(request.encode("utf-8"), (args.server_ip, args.port))

        try:
            data, address = sock.recvfrom(4096)
        except socket.timeout as exc:
            raise TimeoutError("timeout waiting for server DH_REPLY") from exc

    reply = data.decode("utf-8")
    server_id, y_b = parse_reply_message(reply)
    session_key = pow(y_b, a, args.prime)

    print()
    print(f"received from {address[0]}:{address[1]}: {reply}")
    print(f"server id = {server_id}")
    print(f"received public Yb = {y_b}")
    print(f"session key = {session_key}")


if __name__ == "__main__":
    main()
