import random
import string
from datetime import datetime

password_len = 12

def generate_password(length = password_len):
    # 包含大小写字母、数字和特殊字符
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(length))

# 生成密码
password = generate_password()

# 获取当前时间（格式：年-月-日 时:分:秒）
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# 写入文件（追加模式 'a'，自动换行）
with open("passwords.txt", "a", encoding="utf-8") as f:
    f.write(f"[{timestamp}] {password}\n")

print(f"✅ 新密码已生成并保存到 passwords.txt")
print(f"密码: {password}")