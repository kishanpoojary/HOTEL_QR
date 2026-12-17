import qrcode
from PIL import Image

qr = qrcode.QRCode(box_size=10, border=4, error_correction=qrcode.constants.ERROR_CORRECT_H)
qr.add_data("http://192.168.0.107:8501")
qr.make(fit=True)
qr_img = qr.make_image(fill_color=(20, 40, 80), back_color="white").convert("RGBA")

logo = Image.open("logo.png")

# Auto-scale the logo to max 30% of QR width while preserving aspect ratio
max_w = int(qr_img.width * 0.30)
if logo.width > max_w:
    ratio = max_w / logo.width
    logo = logo.resize((max_w, int(logo.height * ratio)), Image.Resampling.LANCZOS)

# Center and paste using 'logo' as the transparency mask
pos = ((qr_img.width - logo.width) // 2, (qr_img.height - logo.height) // 2)
qr_img.paste(logo, pos, mask=logo)
qr_img.save("HOTEL_QR_CODE.png")
