def solve_subset_sum(public_key, ciphertext):
    """Meet-in-the-middle subset-sum solver.

    Return the 0/1 plaintext bits whose selected public-key entries sum to ciphertext.
    """
    n = len(public_key)
    mid = n // 2
    left = public_key[:mid]
    right = public_key[mid:]

    right_sums = {}
    for mask in range(1 << len(right)):
        s = 0
        for i, value in enumerate(right):
            if (mask >> i) & 1:
                s += value
        right_sums.setdefault(s, mask)

    for left_mask in range(1 << len(left)):
        s = 0
        for i, value in enumerate(left):
            if (left_mask >> i) & 1:
                s += value

        need = ciphertext - s
        if need in right_sums:
            right_mask = right_sums[need]
            bits = []
            for i in range(len(left)):
                bits.append("1" if (left_mask >> i) & 1 else "0")
            for i in range(len(right)):
                bits.append("1" if (right_mask >> i) & 1 else "0")
            return "".join(bits)

    raise ValueError("no subset found")


if __name__ == "__main__":
    public_key = [
        615436700291, 415460700271, 15508700231, 846430100773,
        677471501215, 139578302079, 179168604148, 789306608798,
        563224517265, 364498233536, 229056467022, 670323428329,
        115934481316, 44989786476, 518624653302, 149955258190,
        728568829281, 796899516776, 546782575075, 178164449829,
        356328899658, 712657799316, 569303048254, 223205396187,
        446410792374, 892821584748, 524144817108, 132888933895,
        611875519857, 877653387647, 839906074973, 35774353074,
    ]
    ciphertext = 6020587936087

    bits = solve_subset_sum(public_key, ciphertext)
    total = sum(value for value, bit in zip(public_key, bits) if bit == "1")

    print("明文二进制表示:", bits)
    print("验证求和:", total)
    print("验证结果:", total == ciphertext)
