import cv2
import numpy as np

# Load image
img = cv2.imread("Jay.jpeg")

if img is None:
    print("Image not found!")
    exit()

# Resize
img = cv2.resize(img, (600, 600))

# Convert to gray
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Create smooth pencil sketch
invert = cv2.bitwise_not(gray)
blur = cv2.GaussianBlur(invert, (25, 25), 0)
inverted_blur = cv2.bitwise_not(blur)
sketch = cv2.divide(gray, inverted_blur, scale=256.0)

# Increase contrast for clarity
sketch = cv2.equalizeHist(sketch)

# White background canvas
canvas = np.ones((600, 600, 3), dtype=np.uint8) * 255

# Saffron color
saffron = (0, 120, 255)

cv2.namedWindow("Clear Saffron Sketch")

height, width = sketch.shape

# Top → Bottom animation
for y in range(height):

    for x in range(width):

        # Only dark pixels draw karo (clear image banega)
        if sketch[y, x] < 180:
            intensity = 255 - sketch[y, x]
            shade = int(intensity * 0.8)

            canvas[y, x] = (
                max(0, saffron[0] - shade//5),
                max(0, saffron[1] - shade//5),
                saffron[2]
            )

    cv2.imshow("Clear Saffron Sketch", canvas)

    if cv2.waitKey(4) & 0xFF == 27:
        break

cv2.waitKey(0)
cv2.destroyAllWindows()