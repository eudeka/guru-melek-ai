# prepare_assets.py
# Install dependencies: pip install rembg pillow numpy
import os
from rembg import remove
from PIL import Image, ImageFilter, ImageOps

def make_paper_cutout(input_path, output_path, border_size=15):
    inp = Image.open(input_path).convert("RGBA")
    # Hapus background
    no_bg = remove(inp)
    
    # Buat efek stiker kertas putih di sekeliling objek
    alpha = no_bg.split()[3]
    expanded_alpha = alpha.filter(ImageFilter.MaxFilter(border_size * 2 + 1))
    
    white_border = Image.new("RGBA", no_bg.size, (255, 255, 255, 255))
    white_border.putalpha(expanded_alpha)
    
    # Gabungkan border putih dan gambar asli
    final_img = Image.alpha_composite(white_border, no_bg)
    final_img.save(output_path, "PNG")
    print(f"Selesai memotong kliping: {output_path}")

if __name__ == "__main__":
    os.makedirs("public/assets", exist_ok=True)
    # Contoh pemakaian:
    # make_paper_cutout("raw_photos/foto1.jpg", "public/assets/foto1_cutout.png")
