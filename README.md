🖼️ Steganography Tool

A simple image-based steganography tool to hide and extract secret messages inside images using the Least Significant Bit (LSB) method.

✨ Features

Hide secret messages in images (PNG/BMP recommended).

Retrieve hidden messages easily.

Minimalistic and beginner-friendly interface.

Safe message sharing through images.

🚀 Getting Started
Prerequisites

Python 3.x

Pillow library:

pip install pillow

Installation
git clone https://github.com/yourusername/steganography-project.git
cd steganography-project
python main.py

💻 Usage
Hide a Message
from steganography import encode_image

encode_image("cover.png", "secret message", "stego.png")

Extract a Message
from steganography import decode_image

message = decode_image("stego.png")
print(message)

📸 Example
Cover Image	Stego Image

	

Hidden Message: "Meet me at 5 PM"

⚠️ Notes

Use PNG/BMP images for best results (JPEG compression may corrupt data).

Ensure image is large enough to store your message.

Educational and experimental use only.

🤝 Contributing

Fork the repo

Create a branch (git checkout -b feature/new-feature)

Commit your changes (git commit -m 'Add feature')

Push (git push origin feature/new-feature)

Open a pull request

📄 License

This project is licensed under MIT License. See LICENSE
 for details.
