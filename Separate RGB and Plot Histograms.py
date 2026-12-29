import cv2
import matplotlib.pyplot as plt

image = cv2.imread("sample.jpg")

if image is None:
    print("Image not found")
else:
    blue, green, red = cv2.split(image)

    plt.figure(figsize=(10, 6))

    plt.subplot(2, 3, 1)
    plt.imshow(red, cmap="gray")
    plt.title("Red Channel")
    plt.axis("off")

    plt.subplot(2, 3, 2)
    plt.imshow(green, cmap="gray")
    plt.title("Green Channel")
    plt.axis("off")

    plt.subplot(2, 3, 3)
    plt.imshow(blue, cmap="gray")
    plt.title("Blue Channel")
    plt.axis("off")

    plt.subplot(2, 3, 4)
    plt.hist(red.ravel(), 256, [0, 256])
    plt.title("Red Histogram")

    plt.subplot(2, 3, 5)
    plt.hist(green.ravel(), 256, [0, 256])
    plt.title("Green Histogram")

    plt.subplot(2, 3, 6)
    plt.hist(blue.ravel(), 256, [0, 256])
    plt.title("Blue Histogram")

    plt.tight_layout()
    plt.show()
