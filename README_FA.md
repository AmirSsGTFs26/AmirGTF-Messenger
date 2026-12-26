# GTF Binary Converter

برنامه تبدیل فایل‌های عکس، ویدیو و سایر فایل‌ها به رشته‌های صفر و یک و بازیابی آن‌ها.

## خروجی‌ها
- TXT: نمایش بیت‌های واقعی فایل؛ حجم خروجی معمولاً حدود ۸ برابر داده خام است.
- GTFB: قالب اختصاصی با فشرده‌سازی zlib؛ میزان فشرده‌سازی به نوع فایل بستگی دارد.

## اجرای ویندوز
```bash
py -m pip install -r requirements.txt
py main.py
```

## ساخت EXE
```bash
py -m pip install pyinstaller
pyinstaller --onefile --windowed --name GTF-Binary-Converter main.py
```

## ساخت APK
از workflow اندروید در GitHub Actions استفاده کنید.

سازنده: Amirhossein Shojaei Nia
