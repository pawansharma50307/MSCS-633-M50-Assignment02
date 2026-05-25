
# Import required library
import qrcode

# Ask the user to enter a URL
url = input("Enter a URL to generate QR Code: ")

# Create QR code object
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)

# Add URL data to the QR code
qr.add_data(url)

# Generate the QR code
qr.make(fit=True)

# Create image
img = qr.make_image(fill_color="black", back_color="white")

# Save the QR code image
img.save("generated_qrcode.png")

# Display success message
print("QR Code generated successfully!")
print("Saved as generated_qrcode.png")