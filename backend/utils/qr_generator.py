import qrcode
import os

def generate_qr(data: str, filename: str = None) -> str:
    """
    Generates a QR code for the given data.
    Saves it in the 'qr_codes' folder and returns the file path.
    """
    # Ensure qr_codes folder exists
    if not os.path.exists("qr_codes"):
        os.makedirs("qr_codes")

    # Set filename
    if filename is None:
        filename = f"qr_{abs(hash(data))}.png"
    else:
        filename = f"{filename}.png"

    path = os.path.join("qr_codes", filename)

    # Generate QR code properly
    qr = qrcode.QRCode(
        version=1,  # controls size of QR
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(path)  # explicitly save

    return path