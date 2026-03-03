import os

folders = ["src", "inc", "test", "doc", "img", "video"]
for folder in folders:
    if not os.path.exists(folder):
        os.makedirs(folder)
        print(f"已创建文件夹: {folder}")