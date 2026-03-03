# 重命名raw_name -> want_name

import os

raw_name = "xxx"
want_name = "123"

for filename in os.listdir('.'):
    name, ext = os.path.splitext(filename)
    if name == raw_name:
        new_name = want_name + ext
        os.rename(filename, new_name)
        print(f'已经重命名文件: "{filename}" → "{new_name}"')