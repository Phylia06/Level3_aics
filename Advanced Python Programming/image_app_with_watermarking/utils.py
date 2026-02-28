import json
import os
from blind_watermark import WaterMark

UPLOAD_FOLDER = 'static/uploads/'
QR_CODE_FOLDER = 'static/uploads/qr_codes/'

def generate_qr_code(user):
    user_info = {
        "id": user.id,
        "email": user.email
    }
    user_info_json = json.dumps(user_info)

    qr = qrcode.QRCode(
        version=1,  # small QR code (21x21 modules)
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=8,  # This will result in a QR code of 128x128 pixels
        border=4
    )
    qr.add_data(user_info_json)
    qr.make(fit=True)

    qr_image = qr.make_image(fill_color="black", back_color="white")

    # Resize QR code image to 128x128 pixels if necessary
    qr_image = qr_image.resize((128, 128))

    # Save the QR code image
    qr_code_path = os.path.join(QR_CODE_FOLDER, f"user_{user.id}.png")
    qr_image.save(qr_code_path)

    return qr_code_path

def embed_text_watermark(input_file, message, output_file=None):
    filename = os.path.basename(input_file).split('.')[0]
    if not output_file:
        output_file = f'images/tattoues/{filename}.png'
    
    bwm1 = WaterMark(password_img=1, password_wm=1)
    bwm1.read_img(input_file)
    wm = message
    bwm1.read_wm(wm, mode='str')
    bwm1.embed(output_file)
    len_wm = len(bwm1.wm_bit)
    
    print(len_wm)

    return output_file, len_wm

def extract_text_watermark(file, len_wm):
    bwm1 = WaterMark(password_img=1, password_wm=1)
    wm_extract = bwm1.extract(file, wm_shape=len_wm, mode='str')
    return wm_extract


def embed_image_watermark(source_image, watermark_path, output_path):
    bwm = WaterMark(password_wm=1, password_img=1)
    bwm.read_img(source_image)
    bwm.read_wm(watermark_path)
    bwm.embed(output_path)

def extract_image_watermark(source_image, output_path, wm_shape=(128, 128)):
    """
    Extract watermark image from source_image and store the file in output_path
    """
    bwm = WaterMark(password_wm=1, password_img=1)
    bwm1.extract(filename=source_image, wm_shape=wm_shape, out_wm_name=output_path, )

