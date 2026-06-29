"""Basic QR code generator desktop app (Tkinter)."""

import tkinter as tk
from tkinter import filedialog, messagebox

import qrcode
from PIL import ImageTk


class QRApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("QR Generator")
        self.resizable(False, False)
        self.img = None  # current PIL image, kept for saving

        tk.Label(self, text="Text or URL:").pack(padx=12, pady=(12, 0), anchor="w")
        self.entry = tk.Entry(self, width=40)
        self.entry.pack(padx=12)
        self.entry.bind("<Return>", lambda e: self.generate())

        btns = tk.Frame(self)
        btns.pack(pady=8)
        tk.Button(btns, text="Generate", command=self.generate).pack(side="left", padx=4)
        self.save_btn = tk.Button(btns, text="Save…", command=self.save, state="disabled")
        self.save_btn.pack(side="left", padx=4)

        self.preview = tk.Label(self)
        self.preview.pack(padx=12, pady=(0, 12))

    def generate(self):
        text = self.entry.get().strip()
        if not text:
            messagebox.showwarning("QR Generator", "Enter some text or a URL first.")
            return
        self.img = qrcode.make(text)
        self._tk_img = ImageTk.PhotoImage(self.img.resize((280, 280)))
        self.preview.config(image=self._tk_img)
        self.save_btn.config(state="normal")

    def save(self):
        if self.img is None:
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG image", "*.png")],
            initialfile="qrcode.png",
        )
        if path:
            self.img.save(path)
            messagebox.showinfo("QR Generator", f"Saved to {path}")


if __name__ == "__main__":
    QRApp().mainloop()
