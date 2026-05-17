import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read dark image in grayscale
img = cv2.imread("dark_image.jpg", 0)

# Histogram Equalization
equalized = cv2.equalizeHist(img)

# Show pixel intensities
print("Original Image Pixels:\n")
print(img)

print("\nEqualized Image Pixels:\n")
print(equalized)

# Plot images and histograms
plt.figure(figsize=(12,8))

# Original Image
plt.subplot(2,2,1)
plt.title("Original Dark Image")
plt.imshow(img, cmap='gray')

# Original Histogram
plt.subplot(2,2,2)
plt.title("Original Histogram")
plt.hist(img.ravel(), 256, [0,256])

# Equalized Image
plt.subplot(2,2,3)
plt.title("Equalized Image")
plt.imshow(equalized, cmap='gray')

# Equalized Histogram
plt.subplot(2,2,4)
plt.title("Equalized Histogram")
plt.hist(equalized.ravel(), 256, [0,256])

plt.show()