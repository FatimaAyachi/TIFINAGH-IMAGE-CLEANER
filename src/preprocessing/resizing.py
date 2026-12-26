import cv2
import numpy as np

def resize_and_center(crop: np.ndarray, size: int = 128,
                      padding_ratio: float = 0.18) -> np.ndarray:
    """Redimensionne en conservant les proportions et centre sur une toile carrée."""
    size = int(size)
    if not 32 <= size <= 1024:
        raise ValueError("La taille doit être comprise entre 32 et 1024 pixels.")
    padding_ratio = min(max(float(padding_ratio), 0.0), 0.45)
    h, w = crop.shape
    if h == 0 or w == 0:
        raise ValueError("Recadrage vide.")
    inner = max(8, int(size * (1 - 2 * padding_ratio)))
    scale = min(inner / w, inner / h)
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    interpolation = cv2.INTER_AREA if scale < 1 else cv2.INTER_CUBIC
    resized = cv2.resize(crop, (nw, nh), interpolation=interpolation)
    canvas = np.zeros((size, size), dtype=np.uint8)
    x, y = (size - nw) // 2, (size - nh) // 2
    canvas[y:y+nh, x:x+nw] = resized
    return canvas
