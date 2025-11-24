import tkinter as tk
from tkinter import filedialog, PhotoImage
from PIL import Image
import pillow_heif
import os
import sys

pillow_heif.register_heif_opener()

filepath = None

FORMAT_MAP = {
    "jpg": "JPEG",
    "jpeg": "JPEG",
    "png": "PNG",
    "webp": "WEBP",
    "bmp": "BMP",
    "tiff": "TIFF",
    "heic": "HEIC"
}

ALLOWED_EXT = (".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".gif", ".webp", ".heic")

# ---------- Utility Functions ----------
def get_convertible_formats(filepath):
    ext = os.path.splitext(filepath)[1][1:].lower()
    return [fmt for fmt in FORMAT_MAP.keys() if fmt != ext]

def convert_image(output_format):
    global filepath
    if not filepath:
        print("No image selected!")
        return

    input_format = os.path.splitext(filepath)[1][1:].lower()
    if input_format == output_format:
        print("Cannot convert to the same format!")
        return

    base = os.path.splitext(filepath)[0]
    output_path = f"{base}_{output_format}.{output_format}"

    img = Image.open(filepath)
    if output_format in ["jpg", "jpeg", "bmp", "heic"]:
        img = img.convert("RGB")

    if output_format == "heic":
        heif_file = pillow_heif.from_pillow(img)
        heif_file.save(output_path)
    else:
        img.save(output_path, FORMAT_MAP[output_format])

    print(f"Saved: {output_path}")
    return output_path

# ---------- Set Window Icon ----------
def set_window_icon(window):
    try:
        window.iconbitmap("ImageConvert_ICO.ico")  # Title bar icon
    except Exception as e:
        print(f"Could not set ICO icon: {e}")
    try:
        icon_png = PhotoImage(file="ImageConvert_ICO.png")
        window.iconphoto(True, icon_png)  # Taskbar / modern GUI
    except Exception as e:
        print(f"Could not set PNG icon: {e}")

# ---------------- Send-To / CLI Mode ----------------
if len(sys.argv) > 1:
    send_file = sys.argv[1]
    if os.path.isfile(send_file) and send_file.lower().endswith(ALLOWED_EXT):
        filepath = send_file

        root = tk.Tk()
        root.title("Select Format")
        root.geometry("250x120")
        set_window_icon(root)

        tk.Label(root, text=f"Convert: {os.path.basename(filepath)}").pack(pady=5)
        convertible_formats = get_convertible_formats(filepath)
        format_var = tk.StringVar(value=convertible_formats[0])
        tk.OptionMenu(root, format_var, *convertible_formats).pack(pady=5)

        def on_convert():
            convert_image(format_var.get())
            root.destroy()

        tk.Button(root, text="Convert", command=on_convert).pack(pady=5)
        root.mainloop()
        sys.exit()

# ---------------- GUI Mode ----------------
root = tk.Tk()
root.title("ImageConvert")
root.geometry("400x240")
set_window_icon(root)

format_var = tk.StringVar()
file_label = tk.Label(root, text="No file loaded")
status_label = tk.Label(root, text="", fg="green")

def pick_file():
    global filepath
    filepath = filedialog.askopenfilename(
        filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.tiff;*.gif;*.webp;*.heic")]
    )
    if filepath:
        file_label.config(text=f"Loaded: {os.path.basename(filepath)}")
        status_label.config(text="", fg="black")

        convertible_formats = get_convertible_formats(filepath)
        format_var.set(convertible_formats[0])

        menu = format_menu["menu"]
        menu.delete(0, "end")
        for fmt in convertible_formats:
            menu.add_command(label=fmt, command=lambda value=fmt: format_var.set(value))

def gui_convert():
    output_format = format_var.get().lower()
    saved_path = convert_image(output_format)
    if saved_path:
        status_label.config(text=f"Saved: {saved_path}", fg="green")

# ---------------- Layout ----------------
tk.Button(root, text="Choose Image", command=pick_file).pack(pady=10)
file_label.pack()
tk.Label(root, text="Convert to format:").pack()

format_menu = tk.OptionMenu(root, format_var, "")
format_menu.pack()

tk.Button(root, text="Convert", command=gui_convert).pack(pady=20)
status_label.pack()

root.mainloop()
