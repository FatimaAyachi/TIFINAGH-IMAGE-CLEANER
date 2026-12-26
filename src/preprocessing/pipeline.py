from dataclasses import dataclass
import numpy as np
from .grayscale import to_grayscale
from .denoising import remove_noise
from .contrast import enhance_contrast
from .binarization import binarize
from .deskew import correct_skew
from .cropping import crop_character
from .resizing import resize_and_center
from .normalization import normalize_polarity
from src.quality.quality_checker import assess_quality

@dataclass
class PipelineConfig:
    size: int = 128
    denoise: int = 2
    contrast: float = 2.0
    threshold: str = "otsu"
    padding: float = 0.18
    deskew: bool = False
    invert: bool = False

def process_image(image: np.ndarray, config: PipelineConfig):
    """Exécute les étapes dans l'ordre et retourne résultat, métriques et intermédiaires."""
    gray = to_grayscale(image)
    denoised = remove_noise(gray, config.denoise)
    enhanced = enhance_contrast(denoised, config.contrast)
    binary = binarize(enhanced, config.threshold)
    aligned = correct_skew(binary) if config.deskew else binary.copy()
    crop, bbox = crop_character(aligned)
    cleaned = resize_and_center(crop, config.size, config.padding)
    cleaned = normalize_polarity(cleaned, config.invert)
    metrics = assess_quality(gray, aligned, bbox)
    stages = {
        "grayscale": gray,
        "denoised": denoised,
        "contrast": enhanced,
        "binary": binary,
        "cropped": crop
    }
    return cleaned, metrics, stages
