import qrcode

text = input("Enter the text or URL to generate QR code: ")
img = qrcode.make(text)
img.save("qrcode.png")

print("QR code generated and saved as qrcode.png .")