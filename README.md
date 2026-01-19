**QR Code Generator**
=====================

Generate QR codes from text or URLs.

**Features:**

* Support for both text and URL inputs
* Multiple error correction levels (L, M, Q, H)
* Customizable color schemes and logo

**Installation:**
```bash
pip install -r requirements.txt
```
**Usage Examples:**
```python
import qrcode

# Text input
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4
)
qr.add_data('Hello, World!')
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("text_qr.png")

# URL input
url = "https://www.example.com"
qr = qrcode.QRCode(
    version=2,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4
)
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="blue", back_color="white")
img.save("url_qr.png")
```
**API Documentation:**

Refer to the [QR Code Generator API documentation](https://github.com/Yorsh/QR-Code-Generator/blob/master/docs/api.md) for detailed information on available methods and parameters.

**License:**

MIT License. See `LICENSE` file for details.
```