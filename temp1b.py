import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("image.png",0)

print("Original Image Intensities:\n")
print(img)

low=100
high = 180

preserve = img.copy()
preserve[(img>=low) & (img<=high)] = 255;


highlight = np.zeros_like(img)
print(highlight)
highlight[(img>=low) & (img<=high)] = 255

print("\nBackground Preserving:\n")
print(preserve)

print("\nBackground Highlighing:\n")
print(highlight)

plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.title("Orginal Image")
plt.imshow(img,cmap='gray')

plt.subplot(1,3,2)
plt.title("Background Preserving\n")
plt.imshow(preserve,cmap='gray')

plt.subplot(1,3,3)
plt.title("Background Highlighting\n")
plt.imshow(highlight,cmap='gray')

plt.show()