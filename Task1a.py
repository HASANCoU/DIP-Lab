import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read image in grayscale
img = cv2.imread("image.png", 0)

# Show original pixel intensities
print("Original Pixel Intensities:\n")
print(img)

# Find minimum and maximum intensity
r_min = np.min(img)
r_max = np.max(img)

# Contrast Stretching
stretched = ((img - r_min) / (r_max - r_min)) * 255
stretched = stretched.astype(np.uint8)

# Show stretched pixel intensities
print("\nAfter Contrast Stretching:\n")
print(stretched)

# Display images
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.title("Original Image")
plt.imshow(img, cmap='gray')

plt.subplot(1,2,2)
plt.title("Contrast Stretched")
plt.imshow(stretched, cmap='gray')

plt.show()