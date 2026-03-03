import random
import string
import argparse
from datetime import datetime
from pathlib import Path

# 默认配置
DEFAULT_LENGTH = 8
DEFAULT_FILENAME = "passwords.txt"
# 排除易混淆字符：0 (零), O (大写 o), l (小写 L), 1 (一)
SAFE_CHARS = (
    string.ascii_letters.replace('l', '').replace('O', '') +
    string.digits.replace('0', '').replace('1', '') +
    "!@#$%^&*"
)

def generate_password(length: int = DEFAULT_LENGTH, exclude_ambiguous: bool = True) -> str:
    """
    生成高强度随机密码
    
    :param length: 密码长度，默认 12
    :param exclude_ambiguous: 是否排除易混淆字符（如 0/O/l/1）
    :return: 生成的密码字符串
    """
    if length < 4:
        raise ValueError("密码长度至少为 4 位")
    
    chars = SAFE_CHARS if exclude_ambiguous else (string.ascii_letters + string.digits + "!@#$%^&*")
    return ''.join(random.choice(chars) for _ in range(length))

def save_password(password: str, filename: str = DEFAULT_FILENAME) -> None:
    """将密码与时间戳追加写入文件"""
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] {password}\n")
        print(f"✅ 密码已保存到 {Path(filename).resolve()}")
    except IOError as e:
        print(f"❌ 文件写入失败: {e}")

def main():
    parser = argparse.ArgumentParser(description="生成高强度密码并保存到文件")
    parser.add_argument("-l", "--length", type=int, default=DEFAULT_LENGTH,
                        help="密码长度（默认: 12）")
    parser.add_argument("-f", "--file", type=str, default=DEFAULT_FILENAME,
                        help="保存文件名（默认: passwords.txt）")
    parser.add_argument("--allow-ambiguous", action="store_true",
                        help="允许使用易混淆字符（如 0, O, l, 1）")

    args = parser.parse_args()

    try:
        password = generate_password(
            length=args.length,
            exclude_ambiguous=not args.allow_ambiguous
        )
        save_password(password, args.file)
        print(f"🔑 新密码: {password}")
    except ValueError as e:
        print(f"⚠️ 输入错误: {e}")
    except Exception as e:
        print(f"💥 未知错误: {e}")

if __name__ == "__main__":
    main()