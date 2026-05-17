import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load image
img = cv2.imread("image.png")

if img is None:
    print("Image not found!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Contrast stretching
r_min = np.min(gray)
r_max = np.max(gray)

contrast = ((gray - r_min) / (r_max - r_min)) * 255
contrast = contrast.astype(np.uint8)

# Intensity slicing (highlighting)
lower = 100
upper = 180

highlight = np.zeros_like(gray)
highlight[(gray >= lower) & (gray <= upper)] = 255

# Background preserving
background_preserved = gray.copy()
background_preserved[(gray >= lower) & (gray <= upper)] = 255


# ===================== PLOTS =====================
plt.figure(figsize=(12, 8))

# 1. Original image
plt.subplot(2, 3, 1)
plt.imshow(gray, cmap='gray')
plt.title("Original Gray")
plt.axis("off")

# 2. Histogram
plt.subplot(2, 3, 2)
plt.hist(gray.ravel(), bins=256, range=(0,255))
plt.title("Histogram")

# 3. Contrast stretching
plt.subplot(2, 3, 3)
plt.imshow(contrast, cmap='gray')
plt.title("Contrast Stretching")
plt.axis("off")

# 4. Highlight slicing
plt.subplot(2, 3, 4)
plt.imshow(highlight, cmap='gray')
plt.title("Intensity Highlight")
plt.axis("off")

# 5. Background preserving
plt.subplot(2, 3, 5)
plt.imshow(background_preserved, cmap='gray')
plt.title("Background Preserved")
plt.axis("off")

# 6. Pixel matrix preview (small section only)
plt.subplot(2, 3, 6)
plt.imshow(gray[:50, :50], cmap='gray')
plt.title("Pixel Sample (50x50)")
plt.axis("off")

plt.tight_layout()
plt.show()