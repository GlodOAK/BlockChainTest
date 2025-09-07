import hashlib

def sha256_hash(input_string):
    # 创建SHA-256哈希对象
    sha256 = hashlib.sha256()
    # 更新哈希对象(需要将字符串编码为字节)
    sha256.update(input_string.encode('utf-8'))
    # 返回十六进制格式的哈希值
    return sha256.hexdigest()

# 示例用法
if __name__ == "__main__":
    print(sha256_hash("hello"))
