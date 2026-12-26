import cv2
import numpy as np

def binarize(gray: np.ndarray, method: str = "otsu", adaptive_block: int = 31,
             adaptive_c: int = 10) -> np.ndarray:
    """
    Sépare le caractère du fond.
    Sortie standard : caractère blanc (255), fond noir (0).
    """
    method = method.lower()
    if method == "otsu":
        _, result = cv2.threshold(gray, 0, 255,
                                  cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        return result
    if method == "adaptive":
        block = max(3, int(adaptive_block))
        if block % 2 == 0:
            block += 1
        max_block = min(gray.shape)
        if max_block % 2 == 0:
            max_block -= 1
        block = min(block, max_block)
        if block < 3:
            _, result = cv2.threshold(gray, 0, 255,
                                      cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
            return result
        return cv2.adaptiveThreshold(
            gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV, block, int(adaptive_c)
        )
    raise ValueError("Méthode inconnue. Choisir 'otsu' ou 'adaptive'.")
