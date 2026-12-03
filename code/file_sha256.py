import hashlib
import os
import sys

def calculate_sha256(file_path: str) -> str | None:
    """
    计算文件SHA256哈希值，分块读取兼容大文件
    :param file_path: 待计算文件路径
    :return: sha256十六进制字符串；发生异常返回None
    """
    if os.path.isdir(file_path):
        print(f"[错误] 输入路径是文件夹，不是文件：{file_path}")
        return None

    sha256_obj = hashlib.sha256()
    try:
        # rb二进制读模式；4096字节分块，避免一次性加载超大文件进内存
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                sha256_obj.update(chunk)
        return sha256_obj.hexdigest()

    except FileNotFoundError:
        print(f"[错误] 文件不存在：{file_path}")
        return None
    except PermissionError:
        print(f"[错误] 文件权限不足，无法读取：{file_path}")
        return None
    except Exception as e:
        print(f"[错误] 读取异常：{str(e)}")
        return None


if __name__ == "__main__":
    # 命令行参数校验
    if len(sys.argv) != 2:
        print("用法示例：python file_sha256.py test.txt")
        sys.exit(1)

    target_file = sys.argv[1]
    hash_result = calculate_sha256(target_file)
    if hash_result:
        print(f"文件 {target_file} 的SHA256：{hash_result}")
