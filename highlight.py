"""
highlight.py — Extension task: visualise which pixels would be used by embed.py.

Instead of embedding bits, this script colours every pixel that the embedding
algorithm would select and saves the result as highlighted-image.bmp.
"""

from PIL import Image
import random

# ============================================================
# CONFIGURATION  
# ============================================================

key          = 2026
coverImage   = "img/flowers.bmp"
secretFile   = "secret.txt"
outputImage  = "highlighted-image.bmp"

HIGHLIGHT_COLOUR = (255, 0, 0)   # mark selected pixels in red

# ============================================================
# LOAD IMAGE AND CALCULATE HOW MANY PIXELS ARE NEEDED
# ============================================================

image      = Image.open(coverImage).convert("RGB")
dimensions = image.size
pixels     = image.load()

with open(secretFile, "r", encoding="utf-8") as f:
    secret = f.read()

total_pixels = dimensions[0] * dimensions[1]
sbits = ''.join(format(ord(c), 'b').zfill(7) for c in secret)
lbits = format(len(secret), 'b').zfill(14)
bits  = lbits + sbits
bits_needed = len(bits)

print(f"[INFO] Highlighting {bits_needed} pixels out of {total_pixels}")

# ============================================================
# GENERATE THE SAME SHUFFLED ORDER
# ============================================================

shuffledIndices = list(range(total_pixels))
random.seed(key)
random.shuffle(shuffledIndices)

# ============================================================
# COLOUR EVERY USED PIXEL RED
# ============================================================

for i in range(bits_needed):
    x = shuffledIndices[i] % dimensions[0]
    y = shuffledIndices[i] // dimensions[0]
    pixels[x, y] = HIGHLIGHT_COLOUR

# ============================================================
# SAVE
# ============================================================

image.save(outputImage)
print("Highlighted image saved as:", outputImage)
print()
print("Observation: the red dots appear evenly scattered across the")
print("entire image surface. This is expected because random.shuffle()")
print("with a fixed seed produces a pseudo-random permutation — the")
print("selected pixels have no spatial pattern and are not concentrated")
print("in a corner or along an edge.")
print()
print("Cropping robustness: if the stego-image is cropped, some of the")
print("selected pixels will be lost. Because the extractor uses the")
print("full image dimensions to reconstruct coordinates, even a small")
print("crop changes every coordinate mapping and the message cannot be")
print("recovered.")
