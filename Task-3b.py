import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.exposure import match_histograms

# Read images
source = cv2.imread("dark_image.jpg", 0)
reference = cv2.imread("bright_image.png", 0)

# Histogram Matching
matched = match_histograms(source, reference)

matched = matched.astype(np.uint8)

# Display images
plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.title("Source Image")
plt.imshow(source, cmap='gray')

plt.subplot(1,3,2)
plt.title("Reference Image")
plt.imshow(reference, cmap='gray')

plt.subplot(1,3,3)
plt.title("Matched Image")
plt.imshow(matched, cmap='gray')

plt.show()