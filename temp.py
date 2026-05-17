import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("image.png",0)

print("Original Pixel Intensities:\n")
print(img)

r_min = np.min(img)
r_max = np.max(img)

stretched = ((img-r_min)/(r_max-r_min))*255
stretched = stretched.astype(np.uint8)

print("\nAfter Contrast Stretching:\n")
print(stretched)

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.title("Orginal Image")
plt.imshow(img,cmap='gray')

plt.subplot(1,2,2)
plt.title("Contrast Stretched")
plt.imshow(stretched,cmap='gray')

plt.show()