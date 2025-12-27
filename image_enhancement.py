# import cv2

# def enhance_image(image):
#     lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
#     l, a, b = cv2.split(lab)

#     clahe = cv2.createCLAHE(clipLimit=2.0)
#     cl = clahe.apply(l)

#     merged = cv2.merge((cl, a, b))
#     enhanced = cv2.cvtColor(merged, cv2.COLOR_LAB2BGR)

#     kernel = cv2.filter2D(enhanced, -1, 
#               [[0,-1,0],[-1,5,-1],[0,-1,0]])
#     return kernel



import cv2
import numpy as np

def enhance_image(image):
    # Convert to LAB color space for better contrast
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    # Apply CLAHE on lightness channel
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    cl = clahe.apply(l)

    # Merge channels back
    merged = cv2.merge((cl, a, b))
    enhanced = cv2.cvtColor(merged, cv2.COLOR_LAB2BGR)

    # ✅ FIX: kernel MUST be numpy array
    sharpen_kernel = np.array(
        [[0, -1, 0],
         [-1, 5, -1],
         [0, -1, 0]],
        dtype=np.float32
    )

    sharp = cv2.filter2D(enhanced, -1, sharpen_kernel)
    return sharp
