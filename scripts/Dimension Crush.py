from PIL import Image
import tkinter as tk
from tkinter import filedialog, messagebox
import os

# Open file browser to select image
def browse_and_resize():
    root = tk.Tk()
    root.withdraw()  # Hide the main tkinter window

    file_path = filedialog.askopenfilename(
        title="Select a Car Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.webp")]
    )

    if not file_path:
        messagebox.showinfo("Cancelled", "No file selected.")
        return

    try:
        img = Image.open(file_path)
        resized_img = img.resize((250, 250), Image.LANCZOS)

        # Save in same folder with _resized suffix
        base, ext = os.path.splitext(file_path)
        save_path = f"{base}_resized{ext}"
        resized_img.save(save_path)

        messagebox.showinfo("Success", f"Resized image saved to:\n{save_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Could not resize image:\n{e}")

if __name__ == "__main__":
    browse_and_resize()
