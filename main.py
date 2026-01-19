import qrcode
from typing import Optional

def generate_qr_code(data: str, filename: str) -> None:
    """
    Generate a QR code from the given data and save it to the specified file.

    Args:
        data (str): The text or URL to encode in the QR code.
        filename (str): The name of the output file.

    Returns:
        None
    """

    try:
        # Create a new QR code instance
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )

        # Add the data to the QR code
        qr.add_data(data)
        qr.make(fit=True)

        # Create an image from the QR code instance
        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image to the specified file
        img.save(filename)

    except qrcode.exceptions.QRCodeError as e:
        print(f"Failed to generate QR code: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    # Example usage
    data = "https://www.example.com"
    filename = "example_qr_code.png"

    print("Generating QR code...")
    generate_qr_code(data, filename)
    print(f"QR code saved to {filename}")