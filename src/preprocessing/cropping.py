import cv2
import numpy as np

def crop_character(binary: np.ndarray, min_pixels: int = 2):
    """Recadre l'ensemble des pixels du premier plan; ne supprime aucune composante."""
    points = cv2.findNonZero(binary)
    if points is None:
        raise ValueError("Aucun caractère détecté.")
    x, y, w, h = cv2.boundingRect(points)
    if w < min_pixels or h < min_pixels:
        raise ValueError("Zone du caractère trop petite.")
    return binary[y:y+h, x:x+w].copy(), (int(x), int(y), int(w), int(h))
