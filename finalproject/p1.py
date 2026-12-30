
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load the original image
img = cv2.imread(r"C:\Users\elkut\OneDrive\Desktop\finalproject\R.jpg")
if img is None:
    print("Error: Image not found!")
    exit()

# Convert image from BGR to RGB
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Convert image to float
img_float = img.astype(np.float32)

# Generate Gaussian noise
mean = 0
sigma = 25

noise = np.random.normal(
    mean,
    sigma,
    img.shape
)

# Add noise to the image
noisy_img = img_float + noise

# Keep pixel values between 0 and 255
noisy_img = np.clip(noisy_img, 0, 255).astype(np.uint8)

# Display images
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(img)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(noisy_img)
plt.title("Camera Sensor Noise")
plt.axis("off")

plt.show()

# Save noisy image
cv2.imwrite(
    "noisy_image.jpg",
    cv2.cvtColor(noisy_img, cv2.COLOR_RGB2BGR)
)
