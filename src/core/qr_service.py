import qrcode
from io import BytesIO

def generate_qr_png(data):
    qr = qrcode.make(data)
    buf = BytesIO()
    qr.save(buf, format="PNG")
    return buf.getvalue()