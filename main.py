import skimage as ski
print(ski.__version__)

from skimage import io
import matplotlib.pyplot as plt

# Read the image
rgb_image = io.imread("1.jpg")   # shape will be (1411, 1411, 3)
rgb_image1 = io.imread("111.jpg")   # shape will be (1411, 1411, 3)
rgb_image2 = io.imread("5.webp")   # shape will be (1411, 1411, 3)

print(rgb_image.shape)

# Extract only green channel
green_image = rgb_image.copy()
# green_image[:, :, 0] = 0  
green_image[:, :, 1] = 0  
green_image[:, :, 2] = 0  

"""
0- red
1- green
2 - blue
"""

green_image1 = rgb_image1.copy()

green_image2 = rgb_image2.copy()


# green_image[:, :, 0] = 0  
green_image1[:, :, 2] = 0  
green_image1[:, :, 1] = 0  


green_image2[:, :, 1] = 0  
green_image2[:, :, 2] = 0  

# Display
fig, ax = plt.subplots(1, 2, figsize=(10, 5))
ax[0].imshow(rgb_image1)
ax[0].set_title("Original RGB")
ax[0].axis("off")

ax[1].imshow(green_image1)   # no cmap here
ax[1].set_title("Green Channel Image")
ax[1].axis("off")

fig1, ax1 = plt.subplots(1, 2, figsize=(10, 5))
ax1[0].imshow(rgb_image)
ax1[0].set_title("Original RGB")
ax1[0].axis("off")

ax1[1].imshow(green_image)   # no cmap here
ax1[1].set_title("Green Channel Image")
ax1[1].axis("off")

fig2, ax2 = plt.subplots(1, 2, figsize=(10, 5))
ax2[0].imshow(rgb_image2)
ax2[0].set_title("Original RGB")
ax2[0].axis("off")

ax2[1].imshow(green_image2)   # no cmap here
ax2[1].set_title("Green Channel Image")
ax2[1].axis("off")
plt.show()