import cv2
import numpy as np

def remove_noise(gray: np.ndarray, strength: int = 2) -> np.ndarray:
    """Débruitage bilatéral prudent qui préserve mieux les contours."""
    strength = max(0, min(int(strength), 10))
    if strength == 0:
        return gray.copy()
    return cv2.bilateralFilter(gray, d=5, sigmaColor=strength * 5,
                               sigmaSpace=max(1, strength * 2))
