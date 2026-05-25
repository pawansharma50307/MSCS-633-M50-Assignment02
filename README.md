# QR Code Generator using Python

## Overview
This project is a simple QR Code Generator application developed using Python. The program allows users to enter a URL and automatically generates a QR code image that can be scanned using a smartphone or QR scanner.

The project demonstrates the use of external Python libraries, user input handling, and image generation.

---

## Features
- Generate QR codes from URLs
- Save QR codes as PNG image files
- Simple and user-friendly program
- Uses Python and qrcode library

---

## Technologies Used
- Python
- qrcode Library
- Pillow (PIL)

---

## Project Structure

```text
QR-Code-Generator/
│
├── qr_generator.py
├── requirements.txt
├── generated_qrcode.png
└── README.md
```

---

## Installation

### Step 1: Install Python
Download and install Python from the official website:

https://www.python.org/downloads/

---

### Step 2: Install Required Libraries

Run the following command in terminal or command prompt:

```bash
pip install qrcode[pil]
```

---

## How to Run the Program

Open terminal in the project folder and run:

```bash
python qr_generator.py
```

---

## Example

### Input

```text
Enter a URL to generate QR Code:
https://www.bioxsystems.com/
```

### Output

```text
QR Code generated successfully!
Saved as generated_qrcode.png
```

The QR code image will be saved in the project folder.
