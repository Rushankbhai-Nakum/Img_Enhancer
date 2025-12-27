import cv2
from background_blur import apply_background_blur
from face_enhancement import enhance_face
from image_enhancement import enhance_image

image = cv2.imread("../input_images/raw.jpg")

bg_blur = apply_background_blur(image)
face_clear = enhance_face(bg_blur)
final = enhance_image(face_clear)

cv2.imwrite("../output_images/enhanced.jpg", final)
print("Studio-quality portrait generated!")
