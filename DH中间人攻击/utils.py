from math import gcd


def prime_factors(n: int) -> list[int]:
    """返回n的所有质因子"""
    if n < 2:
        return []
    factors = []
    # 处理因子 2
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    # 处理奇数因子
    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 2
    if n > 1:
        factors.append(n)
    return factors


def find_primitive_root(p: int) -> list[int]:
    """返回奇素数 p 的所有原根"""
    # 素数性检查
    if len(prime_factors(p)) != 1:  # 不是素数
        return []
    if p == 2:
        return [1]

    # p-1 的不同素因子
    phi_factors = set(prime_factors(p - 1))

    # 寻找一个原根 g
    g = 0
    for candidate in range(2, p):
        if all(pow(candidate, (p - 1) // q, p) != 1 for q in phi_factors):
            g = candidate
            break

    # 利用 g 生成所有原根
    roots = []
    for d in range(1, p - 1):
        if gcd(d, p - 1) == 1:
            roots.append(pow(g, d, p))
    # 结果排序
    roots.sort()
    return roots


def validate_dh_params(prime: int, primitive_root: int):
    """检查参数的合法性，确保prime是素数且primitive_root是prime的原根"""
    primitive_roots = find_primitive_root(prime)
    if not primitive_roots:
        raise ValueError(f"{prime} is not a valid prime for this experiment")
    if primitive_root not in primitive_roots:
        raise ValueError(f"{primitive_root} is not a primitive root of {prime}")


def build_init_message(client_id, prime, primitive_root, public_key) -> str:
    """构造客户端发起DH协商的文本报文"""
    return f"DH_INIT|{client_id}|{prime}|{primitive_root}|{public_key}"


def build_reply_message(server_id, public_key) -> str:
    """构造服务器回复DH协商的文本报文"""
    return f"DH_REPLY|{server_id}|{public_key}"


def parse_init_message(message) -> tuple[str, int, int, int]:
    """解析客户端发来的DH_INIT报文"""
    parts = message.strip().split("|")
    if len(parts) != 5 or parts[0] != "DH_INIT":
        raise ValueError(f"invalid client init: {message}")

    client_id = parts[1]
    try:
        prime = int(parts[2])
        primitive_root = int(parts[3])
        client_public_key = int(parts[4])
    except ValueError as exc:
        raise ValueError(f"invalid DH_INIT parameters: {parts[2:]}", ) from exc

    return client_id, prime, primitive_root, client_public_key


def parse_reply_message(message) -> tuple[str, int]:
    """解析服务端返回的DH_REPLY报文"""
    parts = message.strip().split("|")
    if len(parts) != 3 or parts[0] != "DH_REPLY":
        raise ValueError(f"invalid server reply: {message}")

    server_id = parts[1]
    try:
        server_public_key = int(parts[2])
    except ValueError as exc:
        raise ValueError(f"invalid server public key: {parts[2]}") from exc

    return server_id, server_public_key
