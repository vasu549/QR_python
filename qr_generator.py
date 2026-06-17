'''
we need the qrcode module to generate qr codes 
--------> pip install qrcode[pil]
'''

import qrcode 

url=input("enter the url to generate the qr code:").strip()

filepath="D:\\github\\qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img=qr.make_image()
img.save(filepath)

print(" qr code was successfully generated and saved at your local space :")

