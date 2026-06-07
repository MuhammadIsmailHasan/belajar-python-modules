import qrcode

img = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=20,
    border=2
)

img.add_data("WIFI:T:WPA2;S:Kost brainy LT2;P:kostbrainy;;")
img.make(fit=True)

img_qr = img.make_image(fill_color="black", back_color="white")
img_qr.save("qr_wifi.png")