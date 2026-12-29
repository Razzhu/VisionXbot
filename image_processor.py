
# ==========================================
# VISIONX AI
# MODULE 01 - IMAGE PROCESSING
# ==========================================

import numpy as np

print("VISIONX AI - IMAGE PROCESSOR")
print("--------------------------------")

# Create a 3x3 image
# Every pixel has 3 color values: R, G, B

image = np.zeros((3, 3, 3), dtype=np.uint8)

# Change the center pixel to red
image[1, 1] = [255, 0, 0]

# Change the top-left pixel to green
image[0, 0] = [0, 255, 0]

# Change the bottom-right pixel to blue
image[2, 2] = [0, 0, 255]

print("Image created successfully!")

print("\nImage dimensions:")
print(image.shape)

print("\nCenter pixel:")
print(image[1, 1])

print("\nComplete image data:")
print(image)

print("\nVISIONX IMAGE PROCESSOR COMPLETE!")
