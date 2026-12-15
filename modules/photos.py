import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
import os
from .paths import asset, open_path

class PhotoViewerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DARK Photos")
        self.root.geometry("996x664")

        self.load_ui_elements()
        self.configure_ui()

        self.image_paths = []
        self.current_image_index = 0

    def load_ui_elements(self):
        self.default_placeholder_image = Image.open(asset("img/default_placeholder.png"))
        self.default_placeholder_photo = ImageTk.PhotoImage(self.default_placeholder_image)

    def configure_ui(self):
        self.configure_bg_label()
        self.configure_title()
        self.configure_buttons()
        self.configure_image_label()

    def configure_bg_label(self):
        self.bg_photo = self.load_image(asset("img/ui_bg.png"))
        self.background_label = tk.Label(self.root, image=self.bg_photo)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1, anchor=tk.NW)

    def load_image(self, path):
        return ImageTk.PhotoImage(Image.open(path))

    def configure_title(self):
        self.title_icon = self.load_image(asset("ico/icons-phsc-100.png"))
        self.title_frame = tk.Frame(self.root, bg="violet")
        self.title_frame.pack(fill=tk.X)

        self.title_icon_label = tk.Label(self.title_frame, image=self.title_icon, bg="violet")
        self.title_icon_label.pack(side=tk.LEFT, padx=10, pady=10)

        self.title_label = tk.Label(self.title_frame, text="DARK Photos", font=("Pulpen Snowman", 24), bg="violet", fg="white")
        self.title_label.pack(side=tk.LEFT, pady=10, padx=(0, 10), anchor=tk.W)

    def configure_buttons(self):
        self.button_frame = tk.Frame(self.root, bg="violet")
        self.button_frame.pack(fill=tk.X, padx=10, pady=10)

        ttk.Button(self.button_frame, text="Scan", command=self.browse_folder).pack(side=tk.LEFT, padx=5, pady=5)
        ttk.Button(self.button_frame, text="Next", command=self.next_photo).pack(side=tk.LEFT, padx=5, pady=5)
        ttk.Button(self.button_frame, text="Previous", command=self.previous_photo).pack(side=tk.LEFT, padx=5, pady=5)
        ttk.Button(self.button_frame, text="Open Folder", command=self.open_folder_containing_image).pack(side=tk.LEFT, padx=5, pady=5)
        ttk.Button(self.button_frame, text="Quit", command=self.root.quit).pack(side=tk.LEFT, padx=5, pady=5)

    def configure_image_label(self):
        self.image_label = tk.Label(self.root, bg="violet")
        self.image_label.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        self.image_label.bind("<Double-Button-1>", self.open_image_default_viewer)

    def browse_folder(self):
        folder_path = filedialog.askdirectory()
        if folder_path:
            self.scan_images_in_folder(folder_path)

    def scan_images_in_folder(self, folder_path):
        self.image_paths = [os.path.join(folder_path, file) for file in os.listdir(folder_path) if file.lower().endswith((".jpg", ".png"))]
        self.current_image_index = 0
        self.update_displayed_image()

    def next_photo(self):
        if self.image_paths:
            self.current_image_index = (self.current_image_index + 1) % len(self.image_paths)
            self.update_displayed_image()

    def previous_photo(self):
        if self.image_paths:
            self.current_image_index = (self.current_image_index - 1) % len(self.image_paths)
            self.update_displayed_image()

    def open_image_default_viewer(self, event):
        if self.image_paths:
            image_path = self.image_paths[self.current_image_index]
            self.open_with_default_viewer(image_path)

    def open_with_default_viewer(self, image_path):
        open_path(image_path)

    def open_folder_containing_image(self):
        if self.image_paths:
            image_path = self.image_paths[self.current_image_index]
            folder_path = os.path.dirname(image_path)
            open_path(folder_path)

    def update_displayed_image(self):
        if self.image_paths:
            image_path = self.image_paths[self.current_image_index]
            image = Image.open(image_path)

            max_width = self.image_label.winfo_width()
            max_height = self.image_label.winfo_height()

            if image.width > max_width or image.height > max_height:
                image = image.resize((int(image.width / 5), int(image.height / 5)), Image.LANCZOS)  # Use LANCZOS or BICUBIC
            else:
                image = image.resize((int(image.width / 5), int(image.height / 5)), Image.LANCZOS)  # Use LANCZOS or BICUBIC

            photo = ImageTk.PhotoImage(image)
            self.image_label.configure(image=photo)
            self.image_label.image = photo
        else:
            placeholder_image = self.default_placeholder_image.resize((self.image_label.winfo_width(), self.image_label.winfo_height()), Image.LANCZOS)  # Use LANCZOS or BICUBIC
            placeholder_photo = ImageTk.PhotoImage(placeholder_image)
            self.image_label.configure(image=placeholder_photo)
            self.image_label.image = placeholder_photo

if __name__ == "__main__":
    root = tk.Tk()
    app = PhotoViewerApp(root)
    app.root.wm_attributes("-topmost", True)  
    root.mainloop()
