"""
Здесь происходит логика обработки изображения
"""
from io import BytesIO
import zipfile
import os


def create_zip_file(output_path):
    zip_buffer = BytesIO()

    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for img in output_path:
            base_name = os.path.basename(img)
            with open(img, 'rb') as sm:
                img_data = sm.read()
                zipf.writestr(base_name, img_data)

    zip_buffer.seek(0)
    return zip_buffer.getvalue()
