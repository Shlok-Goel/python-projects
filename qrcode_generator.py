import qrcode

userInp = input("Enter the URL to convert into QR CODE: ").strip()
fileName = input('Enter the file name: ').strip()

myQR = qrcode.QRCode(box_size=10, border=3)
myQR.add_data(userInp)
image = myQR.make_image(fill_color='black', back_color="white")
image.save(fileName)

print(f'QR CODE saved as {fileName}')
