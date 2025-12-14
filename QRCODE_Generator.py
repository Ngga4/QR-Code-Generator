import qrcode

url = input("Masukkan Link URL : ")
img = qrcode.make(url)
img.save("qrcode.png")
print("QR Code berhasil dibuat dan disimpan sebagai 'qrcode.png'")