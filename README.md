# 🚀 Compress Images Hack

[🇸🇦 قراءة الشرح باللغة العربية](README-AR.md)

A lightning-fast, highly optimized Python script to batch compress heavy `PNG` and `JPG` images and convert them into the modern, ultra-lightweight `WebP` format. Built to help Frontend Developers maximize website performance and Google Lighthouse scores without losing visible image quality.

## ✨ Features
- **Auto-Conversion:** Detects all `PNG` and `JPG` images in a folder and automatically converts them to `WebP`.
- **Smart Resizing:** Prevents excessively large images from ruining load times by scaling them down (default max width: 1200px) while maintaining the exact aspect ratio.
- **Auto-Cleanup:** Deletes the old heavy image files automatically after a successful conversion.
- **Visual Feedback:** Shows you exactly how much size was saved per image in the terminal.

## 🛠️ Installation

1. **Clone this repository** (or just download the `compress.py` file):
   ```bash
   git clone https://github.com/Lxm-0/Compress-Images-Hack.git
   cd Compress-Images-Hack
   ```

2. **Install the required library** (`Pillow`):
   ```bash
   pip install -r requirements.txt
   ```
   *(Or simply run `pip install Pillow`)*

## 🚀 How to Use

Drop `compress.py` into any project folder containing heavy images, open your terminal in that folder, and simply run:

```bash
python compress.py
```

### Advanced Usage (Command Line Arguments)
You don't have to move the script! You can run it from anywhere and specify custom folders, widths, or compression quality:

```bash
# Compress a specific folder
python compress.py -d "C:/path/to/your/project/images"

# Set a custom max width (e.g. 800px) and quality (e.g. 60%)
python compress.py -w 800 -q 60
```

**Available Options:**
- `-d` or `--directory`: Target folder path (Default: current directory `.`)
- `-w` or `--width`: Maximum image width in pixels (Default: 1200)
- `-q` or `--quality`: WebP compression quality from 1-100 (Default: 80)

## 📈 Why WebP?
WebP provides superior lossless and lossy compression for images on the web. Using WebP, webmasters and web developers can create smaller, richer images that make the web faster. It typically reduces file sizes by over **70-80%** compared to PNGs!

---
*Created to keep frontend assets blazingly fast.* ⚡
