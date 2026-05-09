"""
embed.py — Completed solution for image-based steganography.

Goal:
Hide a text message inside a bitmap image by changing one bit in selected pixels.
"""

from PIL import Image
import random


# ============================================================
# 1. CONFIGURATION
# ============================================================

key          = 2026
colourPlane  = 1          # 0 = red, 1 = green, 2 = blue
significantBit = 7        # 7 = least significant bit, 0 = most significant bit
coverImage   = "img/flowers.bmp"
secretFile   = "secret.txt"
outputImage  = "stego-image.bmp"


# ============================================================
# 2. READ THE COVER IMAGE AND SECRET MESSAGE
# ============================================================

image      = Image.open(coverImage).convert("RGB")
dimensions = image.size          # (width, height)
pixels     = image.load()

with open(secretFile, "r", encoding="utf-8") as f:
    secret = f.read()


# ============================================================
# 3. CHECK IMAGE CAPACITY
# ============================================================

total_pixels = dimensions[0] * dimensions[1]

# Convert each character to a 7-bit ASCII binary string
sbits = ''.join(format(ord(char), 'b').zfill(7) for char in secret)

# 14-bit header storing the number of characters
lbits = format(len(secret), 'b').zfill(14)

# Full bitstream: header + message
bits = lbits + sbits

if len(bits) > total_pixels:
    raise ValueError(
        f"Image too small: need {len(bits)} pixels but image has only {total_pixels}."
    )

print(f"[INFO] Secret length : {len(secret)} characters")
print(f"[INFO] Total bits    : {len(bits)}")
print(f"[INFO] Image capacity: {total_pixels} pixels")


# ============================================================
# 4. GENERATE THE PIXEL EMBEDDING ORDER
# ============================================================

shuffledIndices = list(range(total_pixels))
random.seed(key)
random.shuffle(shuffledIndices)


# ============================================================
# 5. HELPER FUNCTION FOR MODIFYING PIXELS
# ============================================================

def modify_pixel(pixel, plane, bit, modifier):
    """
    Modify one colour plane of one pixel.

    pixel    : tuple such as (R, G, B)
    plane    : 0 = red, 1 = green, 2 = blue
    bit      : significant bit position (7 = LSB, 0 = MSB)
    modifier : +1 or -1 direction of modification

    Returns the modified RGB tuple.
    """
    m = modifier * (2 ** (7 - bit))
    r = pixel[0] + m if plane == 0 else pixel[0]
    g = pixel[1] + m if plane == 1 else pixel[1]
    b = pixel[2] + m if plane == 2 else pixel[2]
    return (r, g, b)


# ============================================================
# 6. EMBED THE SECRET BITS INTO THE IMAGE
# ============================================================

for i in range(len(bits)):
    x = shuffledIndices[i] % dimensions[0]
    y = shuffledIndices[i] // dimensions[0]

    # Read the current bit at the chosen plane and position
    p = format(pixels[x, y][colourPlane], 'b').zfill(8)

    if p[significantBit] == '0' and bits[i] == '1':
        pixels[x, y] = modify_pixel(pixels[x, y], colourPlane, significantBit, 1)
    elif p[significantBit] == '1' and bits[i] == '0':
        pixels[x, y] = modify_pixel(pixels[x, y], colourPlane, significantBit, -1)


# ============================================================
# 7. SAVE THE STEGO IMAGE
# ============================================================

image.save(outputImage)
print("Embedding complete. Output saved as:", outputImage)
