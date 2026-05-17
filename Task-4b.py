import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read grayscale image
img = cv2.imread("image.png", 0)

# Low pass filter kernel
kernel = np.ones((3,3), np.float32) / 9

# Apply filter
low_pass = cv2.filter2D(img, -1, kernel)

# Display images
plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.title("Original Image")
plt.imshow(img, cmap='gray')

plt.subplot(1,2,2)
plt.title("Low Pass Filtered")
plt.imshow(low_pass, cmap='gray')

plt.show()