import cv2
import numpy as np

def correct_skew(binary: np.ndarray, max_angle: float = 12.0) -> np.ndarray:
    """Corrige uniquement une inclinaison faible; retourne l'image inchangée sinon."""
    points = cv2.findNonZero(binary)
    if points is None or len(points) < 5:
        return binary.copy()
    angle = cv2.minAreaRect(points)[-1]
    angle = -(90 + angle) if angle < -45 else -angle
    if abs(angle) < 0.15 or abs(angle) > max_angle:
        return binary.copy()
    h, w = binary.shape
    matrix = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1.0)
    return cv2.warpAffine(binary, matrix, (w, h), flags=cv2.INTER_NEAREST,
                          borderMode=cv2.BORDER_CONSTANT, borderValue=0)
