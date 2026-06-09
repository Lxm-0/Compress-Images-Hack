import os
import glob
import argparse
from PIL import Image

def compress_images(directory, max_width=1000, quality=80):
    """
    Compresses all PNG and JPG images in the specified directory,
    resizing them to a maximum width and converting them to highly optimized WebP format.
    """
    print(f"Scanning directory: {directory}")
    
    extensions = ("*.png", "*.jpg", "*.jpeg", "*.PNG", "*.JPG", "*.JPEG")
    files_to_compress = []
    
    for ext in extensions:
        files_to_compress.extend(glob.glob(os.path.join(directory, ext)))

    # Remove duplicates
    files_to_compress = list(set(files_to_compress))

    if not files_to_compress:
        print("No PNG or JPG images found in the specified directory.")
        return

    print(f"Found {len(files_to_compress)} images. Starting compression...\n")
    success_count = 0
    
    for filepath in files_to_compress:
        filename = os.path.basename(filepath)
        name, _ = os.path.splitext(filename)
        new_filename = f"{name}.webp"
        new_filepath = os.path.join(directory, new_filename)
        
        try:
            with Image.open(filepath) as img:
                # 1. Resize if wider than max_width to save memory and bandwidth
                width, height = img.size
                if width > max_width:
                    new_height = int((max_width / width) * height)
                    img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
                
                # 2. Handle color modes safely before saving
                if img.mode in ("P",):
                    img = img.convert("RGBA")
                    
                # 3. Save as highly optimized WebP format
                img.save(new_filepath, "WEBP", quality=quality)
                
            # Calculate size difference
            old_size = os.path.getsize(filepath) / 1024
            new_size = os.path.getsize(new_filepath) / 1024
            savings = 100 - ((new_size / old_size) * 100) if old_size > 0 else 0
            
            print(f"✅ [{savings:.1f}% saved] {filename} -> {new_filename} ({new_size:.1f} KB)")
            
            # 4. Remove original image
            if os.path.exists(new_filepath):
                os.remove(filepath)
                success_count += 1
                
        except Exception as e:
            print(f"❌ Error compressing {filename}: {e}")

    print(f"\n🎉 Success: {success_count}/{len(files_to_compress)} images heavily compressed and converted to WebP!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compress Images Hack - Batch optimize PNG/JPG to WebP.")
    parser.add_argument("-d", "--directory", type=str, default=".", help="Target directory (default: current directory)")
    parser.add_argument("-w", "--width", type=int, default=1200, help="Max width in pixels (default: 1200)")
    parser.add_argument("-q", "--quality", type=int, default=80, help="WebP quality 1-100 (default: 80)")
    
    args = parser.parse_args()
    target_dir = os.path.abspath(args.directory)
    
    compress_images(target_dir, args.width, args.quality)
