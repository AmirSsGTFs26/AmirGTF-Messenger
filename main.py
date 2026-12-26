import os, struct, zlib
from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.button import Button

KV = """
BoxLayout:
    orientation: "vertical"
    padding: "14dp"
    spacing: "10dp"
    canvas.before:
        Color:
            rgba: (0.035, 0.055, 0.10, 1)
        Rectangle:
            pos: self.pos
            size: self.size
    Label:
        text: "[b]GTF BINARY CONVERTER[/b]"
        markup: True
        font_size: "22sp"
        color: (0.25, 0.72, 1, 1)
        size_hint_y: None
        height: "48dp"
    Label:
        text: "تبدیل عکس و ویدیو به صفر و یک و بازیابی فایل"
        size_hint_y: None
        height: "42dp"
    Button:
        text: "انتخاب فایل و ساخت TXT باینری"
        size_hint_y: None
        height: "52dp"
        on_release: app.pick_file("txt")
    Button:
        text: "انتخاب فایل و ساخت GTFB فشرده"
        size_hint_y: None
        height: "52dp"
        on_release: app.pick_file("gtfb")
    Button:
        text: "بازیابی فایل از TXT یا GTFB"
        size_hint_y: None
        height: "52dp"
        on_release: app.pick_file("restore")
    Label:
        text: app.status
        color: (0.75,0.86,1,1)
        text_size: self.width, None
        halign: "center"
        valign: "middle"
    Label:
        text: "GTF | Amirhossein Shojaei Nia"
        font_size: "11sp"
        size_hint_y: None
        height: "28dp"
"""

MAGIC = b"GTFB"
VERSION = 1

class GTFConverterApp(App):
    status = StringProperty("آماده")

    def build(self):
        self.title = "GTF Binary Converter"
        return Builder.load_string(KV)

    def pick_file(self, mode):
        chooser = FileChooserListView(path=os.path.expanduser("~"), filters=["*"])
        layout = BoxLayout(orientation="vertical", spacing=8, padding=8)
        layout.add_widget(chooser)
        buttons = BoxLayout(size_hint_y=None, height="48dp", spacing=8)
        popup = Popup(title="انتخاب فایل", content=layout, size_hint=(0.94, 0.9))
        def choose(*_):
            if chooser.selection:
                path = chooser.selection[0]
                popup.dismiss()
                self.process(path, mode)
        buttons.add_widget(Button(text="انتخاب", on_release=choose))
        buttons.add_widget(Button(text="لغو", on_release=popup.dismiss))
        layout.add_widget(buttons)
        popup.open()

    def process(self, path, mode):
        try:
            if mode == "txt":
                with open(path, "rb") as f:
                    data = f.read()
                name = os.path.basename(path).encode("utf-8").hex()
                out = os.path.splitext(path)[0] + ".txt"
                with open(out, "w", encoding="ascii", newline="\n") as f:
                    f.write("GTF-BINARY-TXT-V1\n")
                    f.write(name + "\n")
                    f.write(format(len(data), "x") + "\n")
                    for i in range(0, len(data), 4096):
                        f.write("".join(f"{b:08b}" for b in data[i:i+4096]) + "\n")
            elif mode == "gtfb":
                with open(path, "rb") as f:
                    data = f.read()
                name = os.path.basename(path).encode("utf-8")
                packed = zlib.compress(data, 9)
                header = MAGIC + struct.pack(">BIQ", VERSION, len(name), len(data)) + name
                out = os.path.splitext(path)[0] + ".gtfb"
                with open(out, "wb") as f:
                    f.write(header + packed)
            else:
                self.restore(path)
                return
            self.status = "فایل ساخته شد: " + out
        except Exception as e:
            self.status = "خطا: " + str(e)

    def restore(self, path):
        if path.lower().endswith(".gtfb"):
            with open(path, "rb") as f:
                raw = f.read()
            if len(raw) < 17 or raw[:4] != MAGIC:
                raise ValueError("فایل GTFB معتبر نیست")
            version, nlen, original_size = struct.unpack(">BIQ", raw[4:17])
            if version != VERSION:
                raise ValueError("نسخه پشتیبانی نمی‌شود")
            name = raw[17:17+nlen].decode("utf-8")
            data = zlib.decompress(raw[17+nlen:])
            if len(data) != original_size:
                raise ValueError("اندازه داده صحیح نیست")
        elif path.lower().endswith(".txt"):
            with open(path, "r", encoding="ascii") as f:
                lines = f.read().splitlines()
            if len(lines) < 3 or lines[0] != "GTF-BINARY-TXT-V1":
                raise ValueError("فایل TXT متعلق به GTF نیست")
            name = bytes.fromhex(lines[1]).decode("utf-8")
            expected = int(lines[2], 16)
            bits = "".join(lines[3:])
            if len(bits) != expected * 8 or any(c not in "01" for c in bits):
                raise ValueError("داده ناقص یا خراب است")
            data = bytes(int(bits[i:i+8], 2) for i in range(0, len(bits), 8))
        else:
            raise ValueError("فقط TXT یا GTFB قابل بازیابی است")
        out = os.path.join(os.path.dirname(path), name)
        if os.path.abspath(out) == os.path.abspath(path):
            out = os.path.join(os.path.dirname(path), "restored_" + name)
        with open(out, "wb") as f:
            f.write(data)
        self.status = "بازیابی شد: " + out

if __name__ == "__main__":
    GTFConverterApp().run()
