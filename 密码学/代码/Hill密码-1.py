import random
from random import randint
from math import gcd
import numpy as np
from ngram_score import ngram_score

# ---------- 参数 ----------
ciphertext0 = 'LBSMBTRIQCVXDGHOGMGDJUUYGEJSNDJNEKEZGAULBSMBTPNNAQCXHXJXGIZDUUYGEJIMIBYRADDUXRXFVGDJUUYGEJFRKXZWCGZNRJTQWUUYGEJFRKXZWHUEDHUVGOPRYLBSMBTZBPAIGTNEKWNXUPLBSMBTZBPAIGTNEUCDDEGAAULBSMBTZBPYATPBZWOZLNTLNNVWJGCWIMVNWOJHLLJNLJXVUQLVCPOGPEGTLAPGMACKYBXNQLFCFFXABKWZPGUIWYWKDLXEKNENNBTCHBDASFPNNTSOCEQLRWJIROEMTESBLAHMDRVDGEJDDLSLXJBMCJSTQGTXIJPAKGQRXCGEZALVTQGNZZPQJDUUMNZYYXNRXYUITQWJHIWSUCVXMDJXQOJTCGYQDRZPLAZQYDVGHVFVMIYCGBPGOCHFVDHWKPGMTBOFYKGEJYJPZIRDFUZQKYTZSGAJJLJXCNDFTNEWIR'
ciphertext = ciphertext0  # 使用完整密文
maxscore = -99e9
fitness = ngram_score('english_quadgrams.txt')  # 确保路径正确

# ---------- 密文向量化 ----------
vcode = []
for i in range(len(ciphertext) // 3):
    vec = np.array([
        (ord(ciphertext[3 * i]) - ord('A')) % 26,
        (ord(ciphertext[3 * i + 1]) - ord('A')) % 26,
        (ord(ciphertext[3 * i + 2]) - ord('A')) % 26
    ])
    vcode.append(vec)

# 整数转字母
dic = {i: chr(ord('A') + i) for i in range(26)}


# ---------- 解密函数 ----------
def hill_decrypt(key_mat):
    """key_mat: 3x3 解密矩阵 (整数, 模26)"""
    plain = ''
    for vec in vcode:
        res = np.dot(vec, key_mat) % 26
        plain += dic[res[0]] + dic[res[1]] + dic[res[2]]
    return plain


# ---------- 检查矩阵在模26下是否可逆 ----------
def is_invertible(mat):
    det = int(round(np.linalg.det(mat))) % 26
    return gcd(det, 26) == 1


# ---------- 主搜索 ----------
NUM_RESTARTS = 30  # 重启次数
STEPS_PER_COL = 1  # 每轮每列尝试次数

for restart in range(NUM_RESTARTS):
    print(f'\n=== Restart {restart + 1}/{NUM_RESTARTS} ===')

    # 随机初始化解密矩阵
    key = np.random.randint(0, 26, size=(3, 3))
    while not is_invertible(key):
        key = np.random.randint(0, 26, size=(3, 3))

    parentscore = fitness.score(hill_decrypt(key))
    print(f'Initial score: {parentscore:.2f}')

    # 进行多轮改进 (每轮依次更新三列 + 列交换)
    for round_idx in range(30):  # 每个重启内迭代30轮
        improved = False

        # 1. 逐列枚举全局最优 (固定其他两列)
        for col in range(3):
            best_col_vec = key[:, col].copy()
            best_score = parentscore

            # 枚举该列所有可能的 26^3 种向量
            for a in range(26):
                for b in range(26):
                    for c in range(26):
                        # 如果三个数都与26不互质，大概率矩阵奇异
                        new_col = np.array([a, b, c])
                        test_key = key.copy()
                        test_key[:, col] = new_col

                        if not is_invertible(test_key):
                            continue

                        score = fitness.score(hill_decrypt(test_key))
                        if score > best_score:
                            best_score = score
                            best_col_vec = new_col.copy()

            # 如果找到了更好的列向量，则更新密钥
            if best_score > parentscore:
                key[:, col] = best_col_vec
                parentscore = best_score
                improved = True
                print(f'  Round {round_idx + 1}, col {col} improved -> score {parentscore:.2f}')

        # 2. 列交换试探
        for (c1, c2) in [(0, 1), (0, 2), (1, 2)]:
            test_key = key.copy()
            test_key[:, [c1, c2]] = test_key[:, [c2, c1]]
            if not is_invertible(test_key):
                continue
            score = fitness.score(hill_decrypt(test_key))
            if score > parentscore:
                key = test_key
                parentscore = score
                improved = True
                print(f'  Round {round_idx + 1}, swap col {c1}<->{c2} -> score {parentscore:.2f}')

        if not improved:
            break  # 本轮无改进，提前结束当前重启

    # 更新全局最优
    if parentscore > maxscore:
        maxscore = parentscore
        print('\n>>> New best key:')
        print(key)
        plain = hill_decrypt(key)
        print(f'>>> Plaintext: {plain.lower()}...')
        print(f'>>> Score: {maxscore:.2f}\n')

print(f'\n===== Final best score = {maxscore:.2f} =====')
