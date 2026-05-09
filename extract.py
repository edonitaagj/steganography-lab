"""
extract.py — Completed solution for image-based steganography.

Goal:
Recover a hidden text message from a stego-image.
"""

from PIL import Image
import random


# ============================================================
# 1. CONFIGURATION  (must match embed.py exactly)
# ============================================================

key            = 2026
colourPlane    = 1       # 0 = red, 1 = green, 2 = blue
significantBit = 7       # 7 = least significant bit
stegoImage     = "stego-image.bmp"


# ============================================================
# 2. READ THE STEGO IMAGE
# ============================================================

image      = Image.open(stegoImage).convert("RGB")
dimensions = image.size
pixels     = image.load()


# ============================================================
# 3. REGENERATE THE SAME PIXEL ORDER
# ============================================================

total_pixels    = dimensions[0] * dimensions[1]
shuffledIndices = list(range(total_pixels))
random.seed(key)
random.shuffle(shuffledIndices)


# ============================================================
# 4. EXTRACT BITS FROM THE IMAGE
# ============================================================

extractedBits = []
for i in shuffledIndices:
    x = i % dimensions[0]
    y = i // dimensions[0]
    p = format(pixels[x, y][colourPlane], 'b').zfill(8)
    extractedBits.append(p[significantBit])


# ============================================================
# 5. READ THE SECRET LENGTH FROM THE FIRST 14 BITS
# ============================================================

extractedLengthBits = extractedBits[:14]
extractedLength     = int(''.join(extractedLengthBits), 2)


# ============================================================
# 6. RECONSTRUCT THE SECRET MESSAGE
# ============================================================

extractedSecretASCII = []
for i in range(extractedLength):
    a = 0
    for j in range(7):
        a += int(extractedBits[14 + i * 7 + j]) * (2 ** (6 - j))
    extractedSecretASCII.append(chr(a))

secret = ''.join(extractedSecretASCII)
print("Recovered message:", secret)
