import numpy as np
from math import gcd

# ================== 辅助函数 ==================
def text_to_num(text, block_size):
    """将文本转换为数字列表，按分组填充"""
    text = text.upper().replace(" ", "")
    # 用 'X' 填充不足的分组
    if len(text) % block_size != 0:
        text += 'X' * (block_size - len(text) % block_size)
    return [ord(c) - ord('A') for c in text]

def num_to_text(numbers):
    """将数字列表转换为文本"""
    return ''.join([chr(n + ord('A')) for n in numbers])

def matrix_mod_inv(matrix, mod):
    """计算矩阵的模逆矩阵"""
    det = int(np.round(np.linalg.det(matrix)))% mod 
    det_inv = None
    # 寻找行列式的模逆元
    for i in range(mod):
        if (det * i) % mod == 1:
            det_inv = i
            break
    if det_inv is None:
        raise ValueError("矩阵不可逆，请检查密钥是否合法")
    # 计算伴随矩阵
    adjugate = np.round(det_inv * np.linalg.inv(matrix) * det).astype(int) % mod
    return adjugate

# ================== 加密函数 ==================
def hill_encrypt(plaintext, key_matrix):
    """Hill 密码加密"""
    block_size = key_matrix.shape[0]
    numbers = text_to_num(plaintext, block_size)
    encrypted_nums = []
    
    # 按分组处理
    for i in range(0, len(numbers), block_size):
        block = np.array(numbers[i:i+block_size])
        encrypted_block = np.dot(key_matrix, block) % 26
        encrypted_nums.extend(encrypted_block.tolist())
    
    return num_to_text(encrypted_nums)

# ================== 解密函数 ==================
def hill_decrypt(ciphertext, key_matrix):
    """Hill 密码解密"""
    block_size = key_matrix.shape[0]
    inv_key = matrix_mod_inv(key_matrix, 26)
    numbers = text_to_num(ciphertext, block_size)
    decrypted_nums = []
    # 按分组处理
    for i in range(0, len(numbers), block_size):
        block = np.array(numbers[i:i+block_size])
        decrypted_block = np.dot(inv_key, block) % 26
        decrypted_nums.extend(decrypted_block.tolist())
    
    return num_to_text(decrypted_nums)

# ================== 使用示例 ==================
if __name__ == "__main__":
    # 密钥矩阵示例（必须可逆且行列式与26互质）
    key_matrix = np.array([[11, 8], [3, 7]])  # 2x2 密钥矩阵
    plaintext = "HELLOWORLD"
    
    # 加密演示
    ciphertext = hill_encrypt(plaintext, key_matrix)
    print(f"加密结果: {ciphertext}")  # 输出密文
    
    # 解密演示
    decrypted_text = hill_decrypt(ciphertext, key_matrix)
    print(f"解密结果: {decrypted_text}")  # 输出明文
  
