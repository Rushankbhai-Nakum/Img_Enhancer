# import cv2
# import mediapipe as mp
# import numpy as np

# mp_selfie = mp.solutions.selfie_segmentation

# def apply_background_blur(image):
#     with mp_selfie.SelfieSegmentation(model_selection=1) as segmenter:
#         rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#         result = segmenter.process(rgb)

#         mask = result.segmentation_mask > 0.1
#         blurred_bg = cv2.GaussianBlur(image, (55, 55), 0)

#         output = np.where(mask[..., None], image, blurred_bg)
#         return output






import cv2
import numpy as np
import mediapipe as mp

def apply_background_blur(image):
    # IMPORTANT: access solutions INSIDE function
    mp_selfie = mp.solutions.selfie_segmentation

    with mp_selfie.SelfieSegmentation(model_selection=1) as segmenter:
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        result = segmenter.process(rgb)

        if result.segmentation_mask is None:
            return image

        mask = result.segmentation_mask > 0.15
        blurred_bg = cv2.GaussianBlur(image, (55, 55), 0)

        output = np.where(mask[..., None], image, blurred_bg)
        return output



