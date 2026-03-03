import qrcode

text = "你好，兄弟"
qr = qrcode.make(text)
qr.save("qrcode.png")
print("📱 二维码已保存为 qrcode.png")