import numpy as np

def normalize_polarity(image: np.ndarray, invert: bool = False) -> np.ndarray:
    """Normalise la polarité : par défaut caractère blanc sur fond noir."""
    return (255 - image) if invert else image.copy()
