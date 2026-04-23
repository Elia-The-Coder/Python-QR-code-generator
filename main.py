import qrcode
import re
import os
from tkinter import *
from tkinter import filedialog, messagebox, colorchooser
from PIL import Image, ImageTk, ImageDraw


class VIPQRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("VIP QR Generator PRO")
        self.root.geometry("650x750")
        self.root.config(bg="#0f172a")
        self.root.resizable(False, False)

        self.qr_img = None
        self.logo_path = None
        self.fill_color = "#000000"
        self.back_color = "#ffffff"

        self.build_ui()

    def build_ui(self):
        # Title
        Label(self.root, text="VIP QR Generator PRO",
              font=("Segoe UI", 22, "bold"),
              fg="#38bdf8", bg="#0f172a").pack(pady=20)

        # URL Entry
        self.url_entry = Entry(self.root, font=("Segoe UI", 14),
                               width=40, justify="center", bd=0)
        self.url_entry.pack(pady=10, ipady=10)
        self.url_entry.insert(0, "https://example.com")

        # Buttons Frame
        frame = Frame(self.root, bg="#0f172a")
        frame.pack(pady=10)

        Button(frame, text="Pick QR Color",
               command=self.pick_fill,
               bg="#1e293b", fg="white").grid(row=0, column=0, padx=5)

        Button(frame, text="Pick Background",
               command=self.pick_back,
               bg="#1e293b", fg="white").grid(row=0, column=1, padx=5)

        Button(frame, text="Add Logo",
               command=self.load_logo,
               bg="#1e293b", fg="white").grid(row=0, column=2, padx=5)

        # Size Slider
        Label(self.root, text="QR Size",
              fg="white", bg="#0f172a").pack()
        self.size_slider = Scale(self.root, from_=5, to=20,
                                 orient=HORIZONTAL, bg="#0f172a",
                                 fg="white", highlightthickness=0)
        self.size_slider.set(10)
        self.size_slider.pack()

        # Generate Button
        Button(self.root, text="Generate QR",
               font=("Segoe UI", 12, "bold"),
               bg="#22c55e", fg="white",
               command=self.generate_qr).pack(pady=15, ipadx=10, ipady=5)

        # Save Button
        Button(self.root, text="Save QR",
               font=("Segoe UI", 12, "bold"),
               bg="#3b82f6", fg="white",
               command=self.save_qr).pack(pady=5, ipadx=10, ipady=5)

        # QR Display
        self.qr_label = Label(self.root, bg="#0f172a")
        self.qr_label.pack(pady=20)

    def validate_url(self, url):
        pattern = re.compile(
            r'^(https?:\/\/)?'
            r'([\da-z\.-]+)\.([a-z\.]{2,6})'
            r'([\/\w \.-]*)*\/?$'
        )
        return re.match(pattern, url)

    def pick_fill(self):
        color = colorchooser.askcolor()[1]
        if color:
            self.fill_color = color

    def pick_back(self):
        color = colorchooser.askcolor()[1]
        if color:
            self.back_color = color

    def load_logo(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if path:
            self.logo_path = path
            messagebox.showinfo("Logo", "Logo loaded!")

    def generate_qr(self):
        data = self.url_entry.get()

        if not self.validate_url(data):
            messagebox.showerror("Error", "Invalid URL")
            return

        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=self.size_slider.get(),
            border=4
        )

        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(
            fill_color=self.fill_color,
            back_color=self.back_color
        ).convert("RGB")

        if self.logo_path:
            img = self.add_logo(img)

        self.qr_img = img

        preview = img.resize((300, 300))
        self.tk_img = ImageTk.PhotoImage(preview)
        self.qr_label.config(image=self.tk_img)

    def add_logo(self, qr_img):
        logo = Image.open(self.logo_path)

        qr_w, qr_h = qr_img.size
        size = qr_w // 4

        logo = logo.resize((size, size))

        mask = Image.new("L", logo.size, 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, size, size), fill=255)

        pos = ((qr_w - size) // 2, (qr_h - size) // 2)
        qr_img.paste(logo, pos, mask)

        return qr_img

    def save_qr(self):
        if not self.qr_img:
            messagebox.showerror("Error", "Generate first")
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png")]
        )

        if path:
            self.qr_img.save(path)
            messagebox.showinfo("Saved", "QR saved successfully!")


if __name__ == "__main__":
    root = Tk()
    app = VIPQRApp(root)
    root.mainloop()