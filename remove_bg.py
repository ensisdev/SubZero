from PIL import Image
import os

def remove_bg(img_path, out_path):
    try:
        # Try to use rembg if it's installed
        from rembg import remove
        with open(img_path, 'rb') as i:
            with open(out_path, 'wb') as o:
                output_data = remove(i.read())
                o.write(output_data)
        print("Logo background removed using rembg.")
    except ImportError:
        # Fallback to simple luminance-based background removal (for dark backgrounds)
        print("rembg not found. Using PIL fallback for black background removal.")
        img = Image.open(img_path).convert("RGBA")
        datas = img.getdata()
        newData = []
        for item in datas:
            # If the pixel is very dark, make it transparent
            if item[0] < 45 and item[1] < 45 and item[2] < 55:
                # Add slight feathering/blending for anti-aliasing could go here, but doing simple threshold
                newData.append((item[0], item[1], item[2], 0))
            else:
                newData.append(item)
        img.putdata(newData)
        img.save(out_path, "PNG")

in_file = r"C:\Users\Enes\.gemini\antigravity\brain\1398c69e-42e6-471d-bbe1-91a39d88141b\subzero_logo_pro_1774624526709.png"
out_file = r"c:\Users\Enes\Desktop\Enes\SubZero\logo.png"

if os.path.exists(in_file):
    remove_bg(in_file, out_file)
else:
    print(f"Error: Input file does not exist: {in_file}")
