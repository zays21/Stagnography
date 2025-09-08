"""
    Image Steganography Project
    Encode and decode hidden messages inside images using LSB method.
"""

# Importing the necessary modules
from tkinter import *
from tkinter import filedialog, messagebox as mb
from PIL import Image

# ----------------- Backend Steganography Functions -----------------
def generate_data(pixels, data):
    """Convert text to binary and encode into image pixels."""
    data_in_binary = [format(ord(i), '08b') for i in data]
    length_of_data = len(data_in_binary)
    image_data = iter(pixels)

    for a in range(length_of_data):
        pixels = [val for val in next(image_data)[:3] +
                          next(image_data)[:3] +
                          next(image_data)[:3]]

        for b in range(8):
            bit = int(data_in_binary[a][b])
            if pixels[b] % 2 != bit:   # if pixel parity doesn't match bit
                if pixels[b] == 0:
                    pixels[b] += 1
                else:
                    pixels[b] -= 1

        # mark end of data
        if a == length_of_data - 1:
            if pixels[-1] % 2 == 0:
                if pixels[-1] == 0:
                    pixels[-1] += 1
                else:
                    pixels[-1] -= 1

        pixels = tuple(pixels)

        yield pixels[:3]
        yield pixels[3:6]
        yield pixels[6:9]



def encryption(img, data):
    """Embed data into the image pixels."""
    size = img.size[0]
    (x, y) = (0, 0)

    for pixel in generate_data(img.getdata(), data):
        img.putpixel((x, y), pixel)
        if size - 1 == x:
            x = 0
            y += 1
        else:
            x += 1


def main_encryption(img, text, new_image_name):
    """Main encryption process with error handling + debug."""
    try:
        img = img.strip().strip('"')
        print(f"[DEBUG] Opening image: {img}")

        if (len(text) == 0) or (len(img) == 0) or (len(new_image_name) == 0):
            mb.showerror("Error", "Please fill all fields before pressing the button.")
            return

        image = Image.open(img, 'r')
        new_image = image.copy()

        # ✅ Add marker at the end of text
        text = text + "###END###"
        print(f"[DEBUG] Text to encode: {text}")

        # Encode the data
        encryption(new_image, text)

        # Save as PNG
        new_image_name = new_image_name + ".png"
        new_image.save(new_image_name, 'PNG')

        print(f"[DEBUG] Encoded image saved as {new_image_name}")
        mb.showinfo("Success", f"Image saved as {new_image_name} in current folder.")

    except Exception as e:
        mb.showerror("Error", f"Something went wrong: {e}")
        print(f"[DEBUG] Error: {e}")



def main_decryption(img, strvar):
    try:
        img = img.strip().strip('"')
        print(f"[DEBUG] Trying to open: {img}")
        image = Image.open(img, 'r')

        data = ''
        image_data = iter(image.getdata())
        print("[DEBUG] Starting decryption loop...")

        while True:
            pixels = [value for value in next(image_data)[:3] +
                                  next(image_data)[:3] +
                                  next(image_data)[:3]]

            binary_string = ''.join(['0' if i % 2 == 0 else '1' for i in pixels[:8]])
            char = chr(int(binary_string, 2))
            data += char

            print(f"[DEBUG] Decoded char: {char}")  # 👈 debugging line

            if data.endswith("###END###"):
                print("[DEBUG] END marker found")
                data = data.replace("###END###", "")
                break

        strvar.set(data)
        print(f"[DEBUG] Final message: {data}")
        mb.showinfo("Success", "Message successfully decoded!")

    except Exception as e:
        mb.showerror("Error", f"Something went wrong: {e}")
        print(f"[DEBUG] Error in decryption: {e}")



# ----------------- GUI Functions -----------------
def encode_image():
    encode_wn = Toplevel(root)
    encode_wn.title("Encode an Image")
    encode_wn.geometry('650x250')
    encode_wn.resizable(0, 0)
    encode_wn.config(bg='AntiqueWhite')

    Label(encode_wn, text='Encode an Image', font=("Comic Sans MS", 15), bg='AntiqueWhite').place(x=230, rely=0)

    Label(encode_wn, text='Select the image (with extension):', font=("Times New Roman", 13),
          bg='AntiqueWhite').place(x=10, y=50)
    Label(encode_wn, text='Enter the data to be encoded:', font=("Times New Roman", 13), bg='AntiqueWhite').place(
        x=10, y=90)
    Label(encode_wn, text='Enter the output file name (without extension):', font=("Times New Roman", 13),
          bg='AntiqueWhite').place(x=10, y=130)

    img_path = Entry(encode_wn, width=35)
    img_path.place(x=350, y=50)

    def browse_image():
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
        img_path.delete(0, END)
        img_path.insert(0, path)

    Button(encode_wn, text="Browse", command=browse_image, bg="LightBlue").place(x=560, y=47)

    text_to_be_encoded = Entry(encode_wn, width=35)
    text_to_be_encoded.place(x=350, y=90)

    after_save_path = Entry(encode_wn, width=35)
    after_save_path.place(x=350, y=130)

    Button(encode_wn, text='Encode the Image', font=('Helvetica', 12), bg='PaleTurquoise',
           command=lambda: [main_encryption(img_path.get(), text_to_be_encoded.get(), after_save_path.get()),
                            encode_wn.destroy()]).place(x=250, y=180)


def decode_image():
    decode_wn = Toplevel(root)
    decode_wn.title("Decode an Image")
    decode_wn.geometry('650x300')
    decode_wn.resizable(0, 0)
    decode_wn.config(bg='Bisque')

    Label(decode_wn, text='Decode an Image', font=("Comic Sans MS", 15), bg='Bisque').place(x=230, rely=0)

    Label(decode_wn, text='Select the image (with extension):', font=("Times New Roman", 12),
          bg='Bisque').place(x=10, y=50)

    img_entry = Entry(decode_wn, width=35)
    img_entry.place(x=350, y=50)

    def browse_image():
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
        img_entry.delete(0, END)
        img_entry.insert(0, path)

    Button(decode_wn, text="Browse", command=browse_image, bg="LightBlue").place(x=560, y=47)

    text_strvar = StringVar()

    Button(decode_wn, text='Decode the Image', font=('Helvetica', 12), bg='PaleTurquoise',
           command=lambda: main_decryption(img_entry.get(), text_strvar)).place(x=250, y=90)

    Label(decode_wn, text='Decoded Text:', font=("Times New Roman", 12), bg='Bisque').place(x=10, y=140)

    text_entry = Entry(decode_wn, width=94, text=text_strvar, state='disabled')
    text_entry.place(x=15, y=170, height=100)


# ----------------- Main Window -----------------
root = Tk()
root.title('Image Steganography Project')
root.geometry('350x220')
root.resizable(0, 0)
root.config(bg='NavajoWhite')

Label(root, text='Image Steganography', font=('Comic Sans MS', 15), bg='NavajoWhite',
      wraplength=300).place(x=50, y=10)

Button(root, text='Encode', width=25, font=('Times New Roman', 13), bg='SteelBlue', command=encode_image).place(
    x=50, y=80)

Button(root, text='Decode', width=25, font=('Times New Roman', 13), bg='SteelBlue', command=decode_image).place(
    x=50, y=130)

# Run the window
root.mainloop()
