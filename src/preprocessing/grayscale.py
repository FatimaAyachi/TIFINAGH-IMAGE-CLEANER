import cv2
import numpy as np

def to_grayscale(image: np.ndarray) -> np.ndarray:
    """Convertit une image BGR ou déjà grise en niveaux de gris."""
    if image.ndim == 2:
        return image.copy()
    if image.ndim == 3 and image.shape[2] == 3:
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    raise ValueError("Format d'image non pris en charge pour la conversion en gris.")
