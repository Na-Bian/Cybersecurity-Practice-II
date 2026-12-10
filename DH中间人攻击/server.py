# 服务端
import argparse
import random
import socket

from utils import validate_dh_params, build_reply_message, parse_init_message

IP_A = "192.168.60.2"  # client的IP地址
IP_B = "192.168.60.1"  # server的IP地址
DEFAULT_PORT = 50000


def main():
    parser = argparse.ArgumentParser(description="DH key exchange UDP server")
    parser.add_argument("--server-ip", default="", help="local IP to bind, empty means OS chooses")
    parser.add_argument("--client-ip", default=IP_A)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--server-id", default="ServerB")
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args()

    # 创建UDP socket并绑定到指定IP和端口
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:

        sock.bind((args.server_ip, args.port))
        sock.settimeout(args.timeout)

        print(f"Waiting for client DH_INIT message on {args.server_ip}:{args.port}...")

        while True:
            # 监听客户端发来的DH_INIT消息
            try:
                data, address = sock.recvfrom(4096)
            except socket.timeout:
                print("timeout waiting for client DH_INIT, server stopped")
                break

            init = data.decode("utf-8")
            client_id, prime, primitive_root, y_a = parse_init_message(init)

            validate_dh_params(prime, primitive_root)

            # 获取私有的随机数b
            b = random.randint(2, prime - 2)
            # 计算服务器端公开计算值 Yb = g^b mod p
            y_b = pow(primitive_root, b, prime)
            reply = build_reply_message(args.server_id, y_b)

            print("Server DH parameters")
            print(f"p = {prime}")
            print(f"g = {primitive_root}")
            print(f"private b = {b}")
            print(f"public Yb = {y_b}")

            session_key = pow(y_a, b, prime)

            # 发送reply消息
            sock.sendto(reply.encode("utf-8"), address)

            print()
            print(f"received from {address[0]}:{address[1]}: {init}")
            print(f"client id = {client_id}")
            print(f"received public Ya = {y_a}")
            print(f"reply sent to {address[0]}:{address[1]}: {reply}")
            print(f"session key = {session_key}")


if __name__ == "__main__":
    main()
