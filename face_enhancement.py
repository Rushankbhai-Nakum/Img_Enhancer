import cv2

def enhance_face(image):
    smooth = cv2.bilateralFilter(image, 9, 75, 75)
    return smooth
