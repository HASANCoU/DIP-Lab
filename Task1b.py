import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read image in grayscale
img = cv2.imread("image.png", 0)

# Show original pixel intensities
print("Original Pixel Intensities:\n")
print(img)

# Intensity range
low = 100
high = 180

# -----------------------------
# 1. Background Preserving
# -----------------------------
preserve = img.copy()

preserve[(img >= low) & (img <= high)] = 255

# -----------------------------
# 2. Background Highlighting
# -----------------------------
highlight = np.zeros_like(img)

highlight[(img >= low) & (img <= high)] = 255

# Show pixel intensities
print("\nBackground Preserving:\n")
print(preserve)

print("\nBackground Highlighting:\n")
print(highlight)

# -----------------------------
# Display Images
# -----------------------------
plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.title("Original")
plt.imshow(img, cmap='gray')

plt.subplot(1,3,2)
plt.title("Background Preserving")
plt.imshow(preserve, cmap='gray')

plt.subplot(1,3,3)
plt.title("Background Highlighting")
plt.imshow(highlight, cmap='gray')

plt.show()